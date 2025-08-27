import tkinter as tk
from tkinter import ttk

class Calories:
    def __init__(self,weight,length,age,gender,daily_activity_level):
        self.weigth=weight        # الوزن
        self.length=length          # الطول
        self.age=age                #السن 
        self.gender=gender             #النوع 
        self.activity=daily_activity_level          #النشاط 

#كلاس فيه الحسابات 
class Calculation(Calories):
    def __init__(self, weight, length, age, gender, daily_activity_level):
        super().__init__(weight, length, age, gender, daily_activity_level)
    
    def indentify_gender(self):
        if self.gender.lower()=='male':
            return "male"
        elif self.gender.lower() == 'female':
            return "female"
        else:
            return "gender unkown "
        
    def indentify_daily_activity_level(self):
        if self.activity=='Sedentary':           #قليل النشاط
            return self.sedentary()
        
        if self.activity=='light active':        #خفيف النشاط
            return self.lightly_active()
        
        if self.activity=='very active':         #عالي النشاط
            return self.very_active()

    def calc(self):
        gender=self.indentify_gender()
        activity=self.indentify_daily_activity_level()

        # معادله الرجاله
        if gender == 'male' and activity=='sedentary':
            return (10*self.weigth+6.25* self.length - 5* self.age +5)*1.2
        
        elif gender == 'male' and activity=='lightly_active':
            return (10*self.weigth+6.25* self.length - 5* self.age +5)*1.375
        
        elif gender == 'male' and activity==' very_active':
            return (10*self.weigth+6.25* self.length - 5* self.age +5)*1.725
        
        # معادله السيدات
        elif gender == 'female' and activity=='sedentary':
            return (10*self.weigth+6.25* self.length - 5* self.age -161) * 1.2
        
        elif gender == 'female' and activity=='lightly_active':
            return (10*self.weigth+6.25* self.length - 5* self.age -161) * 1.375
        
        elif gender == 'female' and activity=='very_active':
            return (10*self.weigth+6.25* self.length - 5* self.age -161) *1.725
        else:
            return "gender unkown"
        
    def sedentary(self):
        return "sedentary"

    def lightly_active(self):
        return "lightly_active"

    def very_active(self):
        return " very_active"

# كلاس بيعرض النتيجة للمستخدم
class get_info(Calculation):
    def __init__(self, weight, length, age, gender, daily_activity_level):
        super().__init__(weight, length, age, gender, daily_activity_level)

    def result(self):
        return f'Welcome your calories is ( {self.calc()} ) '
    

person1=get_info(84,177,19,'male','very active')
print(person1.result())

print()

person2=get_info(80,160,20,'female','light active')
print(person2.result())


# GUI
def calculate_calories():
    try:
        weight = float(entry_weight.get())
        length = float(entry_length.get())
        age = int(entry_age.get())
        gender = combo_gender.get()
        activity = combo_activity.get()

        person = get_info(weight, length, age, gender, activity)
        result_text.set(person.result())
    except:
        result_text.set(" Please enter valid numbers!")

root = tk.Tk()
root.title("Calories Calculator ")
root.geometry("450x500")
root.configure(bg="#f4f6f7")

# Title
tk.Label(root, text="Calories Calculator", font=("Arial", 18, "bold"), fg="#2c3e50", bg="#f4f6f7").pack(pady=15)

# Frame for inputs
frame = tk.Frame(root, bg="#ecf0f1", bd=2, relief="groove")
frame.pack(pady=10, padx=10, fill="both", expand=False)

# Weight
tk.Label(frame, text="Weight (kg):", font=("Arial", 12), bg="#ecf0f1").grid(row=0, column=0, padx=10, pady=8, sticky="w")
entry_weight = tk.Entry(frame, font=("Arial", 12))
entry_weight.grid(row=0, column=1, padx=10, pady=8)

# Height
tk.Label(frame, text="Height (cm):", font=("Arial", 12), bg="#ecf0f1").grid(row=1, column=0, padx=10, pady=8, sticky="w")
entry_length = tk.Entry(frame, font=("Arial", 12))
entry_length.grid(row=1, column=1, padx=10, pady=8)

# Age
tk.Label(frame, text="Age:", font=("Arial", 12), bg="#ecf0f1").grid(row=2, column=0, padx=10, pady=8, sticky="w")
entry_age = tk.Entry(frame, font=("Arial", 12))
entry_age.grid(row=2, column=1, padx=10, pady=8)

# Gender
tk.Label(frame, text="Gender:", font=("Arial", 12), bg="#ecf0f1").grid(row=3, column=0, padx=10, pady=8, sticky="w")
combo_gender = ttk.Combobox(frame, values=["male", "female"], state="readonly", font=("Arial", 12))
combo_gender.grid(row=3, column=1, padx=10, pady=8)

# Activity
tk.Label(frame, text="Activity Level:", font=("Arial", 12), bg="#ecf0f1").grid(row=4, column=0, padx=10, pady=8, sticky="w")
combo_activity = ttk.Combobox(frame, values=["Sedentary", "light active", "very active"], state="readonly", font=("Arial", 12))
combo_activity.grid(row=4, column=1, padx=10, pady=8)

# Button
tk.Button(root, text="Calculate ", command=calculate_calories, font=("Arial", 14, "bold"),
          bg="#27ae60", fg="white", activebackground="#2ecc71", padx=15, pady=5).pack(pady=15)

# Result
result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, wraplength=400, justify="left", font=("Arial", 12), 
         bg="#f4f6f7", fg="#2c3e50").pack(pady=20)

root.mainloop()