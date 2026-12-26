
class ResponseActions:
    """
    Simulates security response actions.
    No real cloud or network changes are performed.
    """

    def block_ip_address(self, ip_address):

        if not ip_address:
            return {
                "success": False,
                "message": "IP address is missing."
            }

        print(f"[SIMULATION] Blocking IP address: {ip_address}")

        return {
            "success": True,
            "action": "BLOCK_IP",
            "target": ip_address,
            "message": f"IP address {ip_address} simulated as blocked."
        }


    def disable_user_account(self, username):

        if not username:
            return {
                "success": False,
                "message": "Username is missing."
            }

        print(f"[SIMULATION] Disabling user account: {username}")

        return {
            "success": True,
            "action": "DISABLE_USER",
            "target": username,
            "message": f"User account {username} simulated as disabled."
        }


    def restrict_cloud_resource(self, resource):

        if not resource:
            return {
                "success": False,
                "message": "Cloud resource is missing."
            }

        print(f"[SIMULATION] Restricting cloud resource: {resource}")

        return {
            "success": True,
            "action": "RESTRICT_RESOURCE",
            "target": resource,
            "message": f"Resource {resource} simulated as restricted."
        }


    def monitor_activity(self, username):

        print(f"[SIMULATION] Monitoring user activity: {username}")

        return {
            "success": True,
            "action": "MONITOR_ACTIVITY",
            "target": username or "UNKNOWN",
            "message": "Activity monitoring record created."
        }


    def log_low_severity_incident(self, threat_name):

        print(f"[SIMULATION] Logging low severity incident: {threat_name}")

        return {
            "success": True,
            "action": "LOG_INCIDENT",
            "target": threat_name or "UNKNOWN",
            "message": "Incident recorded for monitoring."
        }
