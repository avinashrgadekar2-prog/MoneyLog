package com.moneylog.app

import android.app.*
import android.os.Bundle
import android.content.*
import android.graphics.Color
import android.view.*
import android.widget.*
import java.text.SimpleDateFormat
import java.util.*

data class Expense(
    val id: Long,
    val amount: Double,
    val category: String,
    val date: Long,
    val note: String
)

class MainActivity : Activity() {
    private lateinit var root: LinearLayout
    private lateinit var content: LinearLayout
    private val expenses = mutableListOf<Expense>()
    private val categories = listOf("Food","Travel","Shopping","Bills","Health","Entertainment","Subscriptions","Other")
    private val prefs by lazy { getSharedPreferences("moneylog", MODE_PRIVATE) }
    private var budget = 30000.0

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        load()
        buildShell()
        showHome()
    }

    private fun load() {
        budget = prefs.getFloat("budget", 30000f).toDouble()
        val raw = prefs.getString("expenses", "") ?: ""
        if (raw.isNotBlank()) {
            raw.split("|||").forEach { row ->
                val p = row.split("~~~")
                if (p.size >= 5) expenses.add(
                    Expense(p[0].toLong(), p[1].toDouble(), p[2], p[3].toLong(), p[4])
                )
            }
        }
    }

    private fun save() {
        val raw = expenses.joinToString("|||") {
            "${it.id}~~~${it.amount}~~~${it.category}~~~${it.date}~~~${it.note}"
        }
        prefs.edit().putString("expenses", raw).putFloat("budget", budget.toFloat()).apply()
    }

    private fun buildShell() {
        root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.rgb(247,247,245))
        }
        content = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(18), dp(20), dp(8))
        }
        root.addView(content, LinearLayout.LayoutParams(-1, 0, 1f))

        val nav = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            setPadding(dp(8), dp(6), dp(8), dp(8))
            setBackgroundColor(Color.WHITE)
        }
        nav.addView(navButton("Home") { showHome() })
        nav.addView(navButton("History") { showHistory() })
        nav.addView(navButton("Monthly") { showMonthly() })
        root.addView(nav, LinearLayout.LayoutParams(-1, dp(64)))
        setContentView(root)
    }

    private fun navButton(text: String, action: () -> Unit): Button =
        Button(this).apply {
            this.text = text
            setOnClickListener { action() }
            layoutParams = LinearLayout.LayoutParams(0, -1, 1f)
        }

    private fun reset(title: String) {
        content.removeAllViews()
        content.addView(text(title, 29, true))
        content.addView(space(4))
    }

    private fun showHome() {
        reset("MoneyLog")
        val month = currentMonth()
        val spent = expenses.filter { sameMonth(it.date, month) }.sumOf { it.amount }
        val remaining = budget - spent

        content.addView(text(monthName(month), 14, false, Color.GRAY))
        content.addView(space(18))

        val card = card()
        card.addView(text("Monthly spending", 14, false, Color.GRAY))
        card.addView(text(money(spent), 36, true))
        card.addView(space(12))
        card.addView(text("Budget  ${money(budget)}", 14, false, Color.DKGRAY))
        val bar = ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal)
        bar.max = 100
        bar.progress = if (budget > 0) ((spent / budget) * 100).toInt().coerceIn(0,100) else 0
        card.addView(bar, LinearLayout.LayoutParams(-1, dp(10)))
        card.addView(text(if (remaining >= 0) "${money(remaining)} remaining" else "${money(-remaining)} over budget", 14, false,
            if (remaining >= 0) Color.DKGRAY else Color.RED))
        content.addView(card)
        content.addView(space(16))

        val budgetBtn = Button(this).apply {
            text = "Set monthly budget"
            setOnClickListener { budgetDialog() }
        }
        content.addView(budgetBtn)

        content.addView(text("Categories", 19, true))
        content.addView(space(8))
        categories.forEach { cat ->
            val amount = expenses.filter { sameMonth(it.date, month) && it.category == cat }.sumOf { it.amount }
            if (amount > 0) content.addView(row("$cat", money(amount)))
        }

        content.addView(space(14))
        content.addView(text("Recent expenses", 19, true))
        expenses.filter { sameMonth(it.date, month) }.sortedByDescending { it.date }.take(4)
            .forEach { addExpenseRow(it) }

        val add = Button(this).apply {
            text = "+  Add expense"
            setOnClickListener { expenseDialog(null) }
        }
        content.addView(add)
    }

    private fun showHistory() {
        reset("History")
        content.addView(text("All saved expenses", 14, false, Color.GRAY))
        content.addView(space(12))
        val search = EditText(this).apply {
            hint = "Search category or note"
            setSingleLine()
        }
        content.addView(search)
        val list = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        content.addView(list)
        fun refresh() {
            list.removeAllViews()
            val q = search.text.toString().lowercase()
            expenses.sortedByDescending { it.date }.filter {
                q.isBlank() || it.category.lowercase().contains(q) || it.note.lowercase().contains(q)
            }.forEach { e ->
                val b = rowButton("${e.note.ifBlank { e.category }}\n${e.category} • ${date(e.date)}    ${money(e.amount)}")
                b.setOnClickListener { expenseDialog(e) }
                list.addView(b)
            }
        }
        search.addTextChangedListener(SimpleWatcher { refresh() })
        refresh()
    }

    private fun showMonthly() {
        reset("Monthly")
        val month = currentMonth()
        content.addView(text(monthName(month), 17, true))
        content.addView(space(10))
        val total = expenses.filter { sameMonth(it.date, month) }.sumOf { it.amount }
        content.addView(card().apply {
            addView(text("Total spent", 14, false, Color.GRAY))
            addView(text(money(total), 34, true))
        })
        content.addView(space(14))
        categories.map { it to expenses.filter { e -> sameMonth(e.date, month) && e.category == it }.sumOf { e -> e.amount } }
            .filter { it.second > 0 }
            .sortedByDescending { it.second }
            .forEach { (cat, amount) ->
                val pct = if (total == 0.0) 0 else ((amount / total) * 100).toInt()
                content.addView(text("$cat   ${money(amount)}   $pct%", 15, false))
                val p = ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal)
                p.max = 100; p.progress = pct
                content.addView(p, LinearLayout.LayoutParams(-1, dp(8)))
                content.addView(space(12))
            }
    }

    private fun expenseDialog(existing: Expense?) {
        val box = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(dp(24),dp(8),dp(24),0) }
        val amount = EditText(this).apply { hint = "Amount (₹)"; inputType = 2 or 8192; setText(existing?.amount?.toString() ?: "") }
        val note = EditText(this).apply { hint = "Note (optional)"; setText(existing?.note ?: "") }
        val spinner = Spinner(this)
        spinner.adapter = ArrayAdapter(this, android.R.layout.simple_spinner_dropdown_item, categories)
        existing?.let { spinner.setSelection(categories.indexOf(it.category).coerceAtLeast(0)) }
        box.addView(amount); box.addView(spinner); box.addView(note)

        AlertDialog.Builder(this)
            .setTitle(if (existing == null) "Add expense" else "Edit expense")
            .setView(box)
            .setNegativeButton("Cancel", null)
            .setPositiveButton(if (existing == null) "Save" else "Update") { _, _ ->
                val value = amount.text.toString().toDoubleOrNull()
                if (value != null && value > 0) {
                    val e = Expense(existing?.id ?: System.currentTimeMillis(), value, spinner.selectedItem.toString(), existing?.date ?: System.currentTimeMillis(), note.text.toString())
                    if (existing == null) expenses.add(e) else {
                        val i = expenses.indexOfFirst { it.id == existing.id }
                        if (i >= 0) expenses[i] = e
                    }
                    save(); showHome()
                }
            }.show()
    }

    private fun budgetDialog() {
        val input = EditText(this).apply { inputType = 2 or 8192; setText(budget.toString()) }
        AlertDialog.Builder(this).setTitle("Monthly budget").setView(input)
            .setNegativeButton("Cancel", null)
            .setPositiveButton("Save") { _, _ ->
                input.text.toString().toDoubleOrNull()?.takeIf { it > 0 }?.let { budget = it; save(); showHome() }
            }.show()
    }

    private fun addExpenseRow(e: Expense) {
        val b = rowButton("${e.note.ifBlank { e.category }}\n${e.category} • ${date(e.date)}    ${money(e.amount)}")
        b.setOnClickListener { expenseDialog(e) }
        content.addView(b)
    }

    private fun row(a: String, b: String): View {
        val r = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; setPadding(0,dp(7),0,dp(7)) }
        r.addView(text(a,15,true), LinearLayout.LayoutParams(0,-2,1f))
        r.addView(text(b,15,true))
        return r
    }

    private fun rowButton(label: String) = Button(this).apply {
        text = label
        gravity = Gravity.START or Gravity.CENTER_VERTICAL
        setPadding(dp(10),dp(8),dp(10),dp(8))
        layoutParams = LinearLayout.LayoutParams(-1, dp(62)).apply { bottomMargin = dp(5) }
    }

    private fun card() = LinearLayout(this).apply {
        orientation = LinearLayout.VERTICAL
        setPadding(dp(20),dp(18),dp(20),dp(18))
        setBackgroundColor(Color.WHITE)
        layoutParams = LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(8) }
    }

    private fun text(s: String, size: Int, bold: Boolean, color: Int = Color.DKGRAY) =
        TextView(this).apply {
            text = s; textSize = size.toFloat(); setTextColor(color)
            if (bold) setTypeface(null, android.graphics.Typeface.BOLD)
        }

    private fun space(h: Int) = Space(this).apply { layoutParams = LinearLayout.LayoutParams(1,dp(h)) }

    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()
    private fun money(v: Double) = "₹" + if (v % 1.0 == 0.0) v.toInt() else String.format(Locale.US, "%.2f", v)
    private fun date(t: Long) = SimpleDateFormat("dd/MM/yyyy", Locale.US).format(Date(t))
    private fun monthName(t: Long) = SimpleDateFormat("MMMM yyyy", Locale.US).format(Date(t))
    private fun currentMonth() = System.currentTimeMillis()
    private fun sameMonth(a: Long, b: Long): Boolean {
        val x = Calendar.getInstance().apply { timeInMillis = a }
        val y = Calendar.getInstance().apply { timeInMillis = b }
        return x.get(Calendar.YEAR) == y.get(Calendar.YEAR) && x.get(Calendar.MONTH) == y.get(Calendar.MONTH)
    }
}

class SimpleWatcher(private val fn: () -> Unit) : android.text.TextWatcher {
    override fun beforeTextChanged(s: CharSequence?, st: Int, c: Int, a: Int) {}
    override fun onTextChanged(s: CharSequence?, st: Int, b: Int, c: Int) { fn() }
    override fun afterTextChanged(e: android.text.Editable?) {}
}
