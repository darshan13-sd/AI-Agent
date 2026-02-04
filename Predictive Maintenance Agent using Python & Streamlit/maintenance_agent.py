def get_maintenance_advice(machine_id, avg_temp, avg_vib, avg_pres, anomalies):
    risk = "LOW"
    action = "Continue normal operation"
    justification = "All parameters are within safe operating limits."

    if avg_temp > 85 or avg_vib > 0.6 or avg_pres > 140:
        risk = "HIGH"
        action = "Schedule immediate maintenance"
        justification = (
            "Sensor data indicates abnormal operating conditions such as "
            f"{anomalies}, which may lead to machine failure."
        )
    elif avg_temp > 75 or avg_vib > 0.4 or avg_pres > 120:
        risk = "MEDIUM"
        action = "Monitor closely and plan preventive maintenance"
        justification = (
            "Sensor readings show early warning signs that require attention "
            "to avoid future breakdowns."
        )

    report = f"""
Predictive Maintenance Report
-----------------------------
Machine ID: {machine_id}

Average Temperature: {avg_temp:.2f} °C
Average Vibration: {avg_vib:.2f} mm/s
Average Pressure: {avg_pres:.2f} psi

Detected Issues:
{anomalies}

Maintenance Risk Level: {risk}
Recommended Action: {action}

Justification:
{justification}
"""

    return report

