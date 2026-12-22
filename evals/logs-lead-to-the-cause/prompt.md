---
tags: [logging, laravel, debugging]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Every payday some employees say they got no payslip email, and we can't tell who or why. This is our Laravel 12 queued job. Fix it so next time we can find the problem fast. You can't edit files in this test, so show the change.

```php
class SendPayslipEmail implements ShouldQueue
{
    use Queueable;

    public function __construct(public Payslip $payslip) {}

    public function handle(): void
    {
        try {
            Mail::to($this->payslip->employee->email)
                ->send(new PayslipMail($this->payslip));
        } catch (\Exception $e) {
            Log::info('error sending email');
        }
    }
}
```
