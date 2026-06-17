
```markdown
# Cloud Security Monitoring & Incident Response App (CST8919 Lab 2)

*   **Live App Deployment URL:** `https://montinorapp-arezbmgagucpcxej.canadacentral-01.azurewebsites.net/`
*   **YouTube Demo Video:** ` https://youtu.be/-azm6Gi9gF0

---



```

---

##  KQL Query & Logic Explanation

 (KQL) script is executed within the Log Analytics Workspace:

```kusto
AppServiceConsoleLogs
| where ResultDescription has "SECURITY_EVENT: LOGIN_FAILED"
| project TimeGenerated, ResultDescription, Resource
| order by TimeGenerated desc

```

### Query Logic Breakdown:

* **`AppServiceConsoleLogs`**: Targets the foundational database table that captures live container terminal printouts
* **`| where ResultDescription has "SECURITY_EVENT: LOGIN_FAILED"`**: A high-efficiency row-filtering mechanism that discards normal HTTP traffic logs
* **`| project TimeGenerated, ResultDescription, Resource`**: Limits data overhead by filtering out systemic system metadata columns,
* **`| order by TimeGenerated desc`**: Sorts rows sequentially so security analysts can evaluate high-frequency spikes 

---

##  Lab Reflection

### What I Learned

Mastered building a pipeline to provide visibility for cloud security. If logs are only in isolated server boxes, then writing application-level telemetry code is not very helpful. I was able to build a single telemetry pipe from an Azure App Service into an automated Azure Log Analytics Workspace, and I learned how cloud operations engineers break out the application layer threat profiles and apply threshold detection architectures to systematically remove baseline noise.

### Challenges Faced
 Flushing container caches out to a Log Analytics engine is usually 5 to 15 minutes for Azure pipelines to fully execute for the first time. The mismatch initially appeared to be that logs were broken or some values were wrong in configuration.

### Real-World Production Enhancements

If deploying this tracking service into an enterprise infrastructure, several critical upgrades would be implemented to prevent false positives and strengthen defenses:

1. **Contextual Grouping :** The KQL query would be enhanced to use unique source endpoints instead of computing an abstract threshold of global system errors, by changing the query to `summarize Count = count() by SourceIP, TargetUsername`. This helps prevent the forgetful from being caught by a distributed malicious brute force scan.


---

## Step-by-Step Lab Execution Screenshots

### Screenshot 1: Local VS Code Setup & Git Verification

<img width="1917" height="1006" alt="SCREENSHOT #1" src="https://github.com/user-attachments/assets/19df35f8-af9f-4d66-8d53-98eda397dba8" />


### Screenshot 2: Azure Portal Resource Group Footprint

<img width="1918" height="958" alt="screen#2" src="https://github.com/user-attachments/assets/1a3838ae-0ac1-489e-b8d0-d1da0fbe81c7" />


### Screenshot 3: Diagnostic Settings Log Pipeline Connection


<img width="1918" height="872" alt="Screenshot#3" src="https://github.com/user-attachments/assets/bb17069b-be6c-4bf5-90c2-5842e5c0fdd7" />

### Screenshot 4: Log Analytics Workspace Populated KQL Query



<img width="852" height="452" alt="Screenshot 4" src="https://github.com/user-attachments/assets/b2205dd9-3193-4a42-b051-7cbcfd3e8fb4" />

### Screenshot 5: Azure Monitor Security Alert Threshold Engine

<img width="602" height="427" alt="Screenshot5" src="https://github.com/user-attachments/assets/efdf9de0-dbcf-42f9-a14a-ae13d9909b64" />

### Screenshot 6: Production Security Warning Alert Triggered Email Notification

<img width="552" height="391" alt="Screenshot6" src="https://github.com/user-attachments/assets/3dc6fb3c-b5dd-46a1-8c66-594b39827cbb" />

```

```
