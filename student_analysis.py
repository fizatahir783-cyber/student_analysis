import mysql.connector
import numpy as np
# MySQL server ke credentials
conn = mysql.connector.connect(
    host="localhost",       # ya aapka host
    user="fiza",       # MySQL username
    password="fizapassword",  # MySQL password
    database="school",      # database ka naam
    auth_plugin='mysql_native_password'
)

# Cursor create karna
cursor = conn.cursor()

# Step 4: Data fetch karo
cursor.execute("SELECT marks1, marks2, marks3 FROM Students")
data = cursor.fetchall()

# Step 5: NumPy array me convert karo
arr = np.array(data)

# Step 6: Analysis
print("All Marks Data:\n", arr)
print("Average Marks (per subject):", np.mean(arr, axis=0))
print("Overall Average Marks:", np.mean(arr))
print("Highest Marks:", np.max(arr))
print("Lowest Marks:", np.min(arr))

# Step 7: Topper nikalna
cursor.execute("SELECT name, (marks1+marks2+marks3)/3.0 AS avg_marks FROM Students ORDER BY avg_marks DESC LIMIT 1")
topper = cursor.fetchone()
print("Topper:", topper)

# Close connection
conn.close()