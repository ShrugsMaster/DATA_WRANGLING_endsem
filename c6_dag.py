import pendulum
from airflow.sdk import dag, task


@dag(
    schedule=None,
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=False,
)
def data_quality_gate():

    # 1) check_quality: work out the null percentage
    @task
    def check_quality():
        total = 500
        nulls = 10
        null_pct = round(nulls / total * 100, 2)
        print(f"Null %: {null_pct}")
        return null_pct

    # 2) decide: branch on the null percentage
    @task.branch
    def decide(null_pct):
        if null_pct > 5:
            return "send_alert"
        return ["load_warehouse", "refresh_cache"]

    # 3) bash tasks
    @task.bash
    def send_alert():
        return 'echo "ALERT: null % is above 5"'

    @task.bash
    def load_warehouse():
        return 'echo "Loading data into the warehouse"'

    @task.bash
    def refresh_cache():
        return 'echo "Refreshing the cache"'

    # publish_report runs after whichever path ran
    @task(trigger_rule="none_failed_min_one_success")
    def publish_report():
        print("Report published")

    branch = decide(check_quality())
    branch >> [send_alert(), load_warehouse(), refresh_cache()] >> publish_report()


data_quality_gate()
