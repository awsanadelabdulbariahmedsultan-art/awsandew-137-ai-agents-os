"""
================================================================================
MODULE    : Scheduler - the recurring half of the company
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import time

import schedule

from core.runtime import Runtime


def build(runtime: Runtime) -> None:
    runtime.bus.echo = True

    def monday():
        runtime.bus.publish("monday.run", {}, source="scheduler")

    def overdue():
        invoices = runtime.db.query("money.db",
                                    "SELECT client, 30 AS days_overdue FROM transactions "
                                    "WHERE invoice_status='open'")
        runtime.departments["back_office"].overdue_check(invoices)

    def budget():
        runtime.departments["marketing"].weekly_budget_cycle()

    schedule.every().monday.at("07:00").do(monday)
    schedule.every().day.at("08:00").do(overdue)
    schedule.every().monday.at("04:00").do(budget)


def run_forever(runtime: Runtime) -> None:
    build(runtime)
    print("Scheduler running: Monday page 07:00 · overdue check 08:00 · budget Monday 04:00")
    while True:
        schedule.run_pending()
        time.sleep(30)


if __name__ == "__main__":
    run_forever(Runtime(echo=True))
