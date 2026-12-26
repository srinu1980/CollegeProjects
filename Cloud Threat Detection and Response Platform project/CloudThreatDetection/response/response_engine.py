
from response.response_actions import ResponseActions

from response.response_logger import (
    create_response_table,
    save_response
)


class IncidentResponseEngine:

    def __init__(self):

        # Create response action object
        self.actions = ResponseActions()

        # Create database table
        create_response_table()


    def execute_action(self, alert_id, response_result):
        """
        Execute and record a simulated response.
        """

        print(response_result["message"])

        save_response(alert_id, response_result)


    def handle_alert(self, alert, alert_id):
        """
        Select response actions based on threat severity.
        """

        if not alert_id:
            print("Cannot respond: alert was not saved in database.")
            return

        severity = alert.get("severity", "LOW").upper()

        username = alert.get("user")

        ip_address = alert.get("ip_address")

        resource = alert.get("resource")

        threat_name = alert.get("threat_name")

        print("\n========== INCIDENT RESPONSE ==========")

        print("Alert ID:", alert_id)

        print("Threat:", threat_name)

        print("Severity:", severity)

        # CRITICAL severity response
        if severity == "CRITICAL":

            print("\nExecuting CRITICAL response actions...")

            result = self.actions.block_ip_address(ip_address)
            self.execute_action(alert_id, result)

            result = self.actions.disable_user_account(username)
            self.execute_action(alert_id, result)

        # HIGH severity response
        elif severity == "HIGH":

            print("\nExecuting HIGH severity response...")

            result = self.actions.block_ip_address(ip_address)
            self.execute_action(alert_id, result)

            result = self.actions.restrict_cloud_resource(resource)
            self.execute_action(alert_id, result)

        # MEDIUM severity response
        elif severity == "MEDIUM":

            print("\nExecuting MEDIUM severity response...")

            result = self.actions.monitor_activity(username)
            self.execute_action(alert_id, result)

        # LOW severity response
        else:

            print("\nExecuting LOW severity response...")

            result = self.actions.log_low_severity_incident(threat_name)
            self.execute_action(alert_id, result)

        print("Incident response completed.")

        print("=======================================\n")
