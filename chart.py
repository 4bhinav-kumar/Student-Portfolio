import matplotlib.pyplot as plt

# Data
skills = ['HTML', 'Git', 'Python']
proficiency = [80, 75, 70]

# Create chart
plt.bar(skills, proficiency, color=['orange', 'red', 'blue'])
plt.xlabel('Skills')
plt.ylabel('Proficiency Level (%)')
plt.title('Student Skill Levels')

# Save chart image
plt.savefig('chart.png')
print("Chart generated and saved as chart.png")
