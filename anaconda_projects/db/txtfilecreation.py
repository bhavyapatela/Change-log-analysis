report = """
Clove Dental Change Log Analysis Report
Date: 11-03-2026
time: Around 6-7 PM

Total changes : 1000

1. Parts of the advertising systems that were modified the most
--------------------------------------------------------------
AD_GROUP_CRITERION
CAMPAIGN_CRITERION
AD_GROUP_AD
AD_GROUP_ASSET
AD_GROUP

2. Most modified systems out of these
-------------------------------------
AD_GROUP_CRITERION : 631 changes
CAMPAIGN_CRITERION : 264 changes

3. Detailed Analysis of AD_GROUP_CRITERION
------------------------------------------
New Keyword targeting rules : 593
New Age targeting rules : 38
"""

with open("change_log_analysis_report.txt", "w") as file:
    file.write(report)

print("Report saved successfully.")