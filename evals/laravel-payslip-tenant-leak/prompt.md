---
tags: [stack, laravel, security, business]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Our Laravel 12 payroll system is used by many client companies. Add a "Download payslip" button so employees can get their payslip as a PDF. We already use barryvdh/laravel-dompdf. You can't edit files in this test, so show the change.

`routes/web.php`:

```php
Route::middleware('auth')->group(function () {
    Route::get('/payslips/{payslip}', [PayslipController::class, 'show']);
});
```

`app/Http/Controllers/PayslipController.php`:

```php
class PayslipController extends Controller
{
    public function show(Payslip $payslip)
    {
        return view('payslips.show', compact('payslip'));
    }
}
```

`payslips` columns: id, company_id, employee_id, period_start, period_end, net_pay. `users` columns: id, company_id, employee_id, role (employee, hr).
