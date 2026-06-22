# BAND A ALGORITHMS AND STRUCTURES:
# OOP (INHERITANCE + OVERRIDING + POLYMORPHISM + AGGREGATION) (ONE EXAMPLE IS BASEGOALS CLASS - LINE 603)
# PRIORITY QUEUE (MENTAL HEALTH CLASS - LINE 861)
# HASHING (DATABASE CLASS - LINE 1302)
# RELATIONAL DATABASE (DATABASE CLASS - LINE 1302)
# SQL QUERIES (DATABASE CLASS - LINE 1302)
# LIST OPERATIONS (APPENDING, SEARCHING, ITERATING, MANIPULATION, CONCATENATING) (ONE EXAMPLE IS AT END OF GETUSABLEDATA() IN GOALS CLASS - LINE 688)
# MERGE SORT (USES RECURSION ALSO) (DATABASE CLASS - LINE 1302)
# A LEVEL MATHAMATICAL FORMULAE AND CONCEPTS (FINDING PMCC VALUE AND REGRESSION LINE EQUAITON) (TRENDS CLASS - LINE 276)

import tkinter as tk
import sqlite3
from datetime import datetime
from datetime import timedelta
from tkcalendar import Calendar
from tkinter import messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np
import random


class Menu(tk.Frame): # These are child classes and also child frames of the intial frame
    def __init__(self, holder, controller): # Controller replaces "self" from the App class and allows all child classes to use its methods and attributes.
        super().__init__(holder)            # Basically becoming an instance of the App class
        self.controller = controller
        
        # CREATES THE LAYOUT GRID OF THE PAGE
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
        
        #CREATES THE WIDGETS NEEDED FOR THE UI IN THE MENU PAGE.
        Menu_label = tk.Label(self, text="MENU", font=("Comic Sans MS", 30, "bold"))
        Menu_label.grid(row=0, column=4, sticky = "nsew")
        
        Enter_Daily_Steps_Button = tk.Button(self, text="ENTER DAILY STEPS", font=("Comic Sans MS", 15, "bold"),  width=40, height=3,  bg="#ADD8E6", command=lambda: self.controller.show_frame(EnterSteps)) # Lambda allows the function to only be executed once the button is pressed otherwise it executes it straight away.
        Enter_Daily_Steps_Button.grid(row=2, column=2)
        
        Trends_Button = tk.Button(self, text="TRENDS", font=("Comic Sans MS", 15, "bold"),  width=40, height=3,  bg="#FFDAB9", command=lambda: self.controller.show_frame(Trends))
        Trends_Button.grid(row=2, column=6)
        
        History_Button = tk.Button(self, text="MY HISTORY", font=("Comic Sans MS", 15, "bold"), width=40, height=3,  bg="#E6E6FA", command=lambda: self.controller.show_frame(History))
        History_Button.grid(row=4, column=2)
        
        Leaderboard_Button = tk.Button(self, text="LEADERBOARD", font=("Comic Sans MS", 15, "bold"), width=40, height=3,  bg="#90EE90", command=lambda: self.controller.show_frame(Leaderboard))
        Leaderboard_Button.grid(row=4, column=6)
        
        MentalHealth_Button = tk.Button(self, text="MENTAL HEALTH QUOTES", font=("Comic Sans MS", 15, "bold"), width=40, height=3,  bg="#FFC0CB", command=lambda: self.controller.show_frame(MentalHealth))
        MentalHealth_Button.grid(row=6, column=6)
        
        Settings_Button = tk.Button(self, text="SETTINGS", font=("Comic Sans MS", 15, "bold"), width=20, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Settings))
        Settings_Button.grid(row=0, column=6)
        
        Goals_Button = tk.Button(self, text="GOALS", font=("Comic Sans MS", 15, "bold"), width=40, height=3,  bg="#FFC0CB", command=lambda: self.controller.show_frame(Goals))
        Goals_Button.grid(row=6, column=2)
        
# Gets top 3 step counts for a given time frame
# Uses merge sort to sort relevent data from database
class Leaderboard(tk.Frame):
    def __init__(self, holder, controller):
        super().__init__(holder)
        self.controller = controller
        self.show = False
        self.Days_In_Week = 7
        self.Days_In_Month = 30
        self.Days_In_Year = 365
        self.Days_In_Two_Years = 730
        
        # CREATES THE LAYOUT GRID FOR ALL WIDGETS FOR READBALE UI
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
        
        #CREATES ALL THE WIDGETS NEEDED FOR UI IN LEADERBOARD
        Ledaerboard_Label = tk.Label(self, text="LEADERBOARD", font=("Comic Sans MS", 30, "bold"))
        Ledaerboard_Label.grid(row=0, column=2, columnspan=5, sticky="nsew")
        
        Instructions = tk.Label(self, text="Choose A Time Frame To See Leaderboard:", font=("Comic Sans MS", 20, "bold"))
        Instructions.grid(row=1, column=1,columnspan=3, sticky = "nsew")
        
        Menu_Button = tk.Button(self, text="MENU", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Menu))
        Menu_Button.grid(row=0, column=7, sticky="e")
        
        LastWeek_Label = tk.Button(self, text="LAST WEEK", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetLeaderboard("LAST WEEK"))
        LastWeek_Label.grid(row=2, column=1)
        
        LastMonth_Label = tk.Button(self, text="LAST MONTH", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetLeaderboard("LAST MONTH"))
        LastMonth_Label.grid(row=2, column=2)
        
        LastYear_Label = tk.Button(self, text="LAST YEAR", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetLeaderboard("LAST YEAR"))
        LastYear_Label.grid(row=4, column=1)
        
        Last2Year_Label = tk.Button(self, text="LAST 2 YEARS", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetLeaderboard("LAST 2 YEARS"))
        Last2Year_Label.grid(row=4, column=2)
    
    def RefreshPage(self):
        if self.show:
            self.Heading.config(text = "")
            for label in self.Top_3:
                label.config(text = "") # Gets all 3 labels which show the outputs and makes them blank to refresh the page.
            self.show = False
    
    # GET THE DATA FROM THE DATABASE AND SORT IT AND EXTRACT THE RELEVENT 
    def GetLeaderboard(self, Time_Frame):
        self.Sorted_steps = []
        self.array = []
        self.Data_array = self.controller.database.GetSteps()

        if Time_Frame == "LAST WEEK":
            time = self.Days_In_Week
        if Time_Frame == "LAST MONTH":
            time = self.Days_In_Month
        if Time_Frame == "LAST YEAR":
            time = self.Days_In_Year
        if Time_Frame == "LAST 2 YEARS":
            time = self.Days_In_Two_Years
            
        self.Sorted_data = self.controller.database.MergeSort(self.Data_array)
        self.Data_array.reverse()
        self.ShowLeaderboard(self.Sorted_data, time)
    
    # UPDATES THE UI AND EXTRACTS THE TOP 3 OR LESS IF NOT ENOUGH DATA
    def ShowLeaderboard(self, Sorted_data, time):
        self.ClearLeaderboard()
        Date_array = []
        Usable_array = []
        self.Top_3 = []
        
        self.show = True
        # UPDATES THE UI SO THAT THE TEXT IS THE THE SAME AS THE TIME FRAME CHOSEN.
        if time == self.Days_In_Week:
            self.Heading = tk.Label(self, text="TOP 3 FROM LAST WEEK", font=("Comic Sans MS", 30, "bold"))
            self.Heading.grid(row=1, column=6, columnspan=5, sticky="nsew")
        elif time == self.Days_In_Month:
            self.Heading = tk.Label(self, text="TOP 3 FROM LAST MONTH", font=("Comic Sans MS", 30, "bold"))
            self.Heading.grid(row=1, column=6, columnspan=5, sticky="nsew")
        elif time == self.Days_In_Year:
            self.Heading = tk.Label(self, text="TOP 3 FROM LAST YEAR", font=("Comic Sans MS", 30, "bold"))
            self.Heading.grid(row=1, column=6, columnspan=5, sticky="nsew")
        elif time == self.Days_In_Two_Years:
            self.Heading = tk.Label(self, text="TOP 3 FROM LAST TWO YEARS", font=("Comic Sans MS", 30, "bold"))
            self.Heading.grid(row=1, column=6, columnspan=5, sticky="nsew")
        
        # USES THE TIME FRAME SELECTED TO SEE IF THE ITEMS AT THE TOP OF THE LIST ARE USABLE OR NOT (IN CHOSEN TIEM FRAME) BASED ON THEIR DATES.
        for index in range (0,len(Sorted_data)):
            self.DatePlain = Sorted_data[index][1]
            now = datetime.now()
            Date_object = datetime.strptime(self.DatePlain, "%d-%m-%Y")
            change_in_days = now - Date_object
            if change_in_days.days < time:
                Usable_array.append(Sorted_data[index])
        
        #GOES UNTIL 3 OR IF LENGHT IS LESS THAN 3 THEN IT JUST GOES TILL THE LENGHT OF THE USABLE ARRAY.
        if len(Usable_array) > 3:        
            for index in range (0,3):
                self.DatePlain = Usable_array[index][1]
                Date_array.append(self.DatePlain)
        else:
            for index in range (0,len(Usable_array)):
                self.DatePlain = Usable_array[index][1]
                Date_array.append(self.DatePlain)
        
        # USES LENGTH AND DATA OF THE USABLE DATA TO UPDATE THE UI
        for i in range(3):
            if i < len(Usable_array):
                print_text = f"{Usable_array[i][0]}    |    {Date_array[i]}"
            else:
                print_text = "Not Enough Data"

            label = tk.Label(self, text=print_text, font=("Comic Sans MS", 20, "bold"))
            label.grid(row=2 + i, column=6, columnspan=5, sticky="nsew")
            self.Top_3.append(label)
      
    # DELETES THE LABELS WHICH DISPLAYED THE LAST RESULT OF CHECKING THE LEADERBOARD.
    def ClearLeaderboard(self):
        if hasattr(self, "Top_3"):
            for label in self.Top_3:
                label.destroy()

# ALLOWS USER TO ENTER STEP DATA FOR ANY GIVEN DATE AND VERIFIES THAT THE DATE IS EMPTY AND THE STEPS ENTERED ARE VALID.
# STORES THE STEPS IN THE DATABASE.
class EnterSteps(tk.Frame):
    def __init__(self, holder, controller):
        super().__init__(holder)
        self.controller = controller
        self.date = ""
        self.Steps = 0
        self.acceptable_days = ("Workday", "Holiday")
        self.today = datetime.now().date() # Gets time current date as an object of datetime and only chooses the date part not the time
        self.selected = ""
        
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
        
        Title = tk.Label(self, text="ENTER DAILY STEPS", font=("Comic Sans MS", 30, "bold"))
        Title.grid(row=0, column=3,columnspan=3, sticky = "nsew")
        
        Menu_Button = tk.Button(self, text="MENU", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Menu))
        Menu_Button.grid(row=0, column=6)
        
        self.cal = Calendar(self, selectmode = 'day', year = self.controller.current_time.year, month = self.controller.current_time.month, day = self.controller.current_time.day, date_pattern='DD-MM-YYYY')
        self.cal.grid(row=2, column=1, columnspan=3, rowspan=3, sticky="nsew")
        
        Instructions1 = tk.Label(self, text="Choose A Date And Enter Step Count And Date Type:", font=("Comic Sans MS", 20, "bold"))
        Instructions1.grid(row=1, column=3,columnspan=3, sticky = "nsew")
        
        EnterButton = tk.Button(self, text="Enter Data", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.get_entry())
        EnterButton.grid(row=6, column=5, sticky = "nsew")
        
        self.selected = tk.StringVar(self, "Select A Date Type")
        
        self.dropdown = tk.OptionMenu(self, self.selected, *self.acceptable_days)
        self.dropdown.grid(row=4, column=5, sticky = "nsew")
        self.dropdown.config(font=("Comic Sans MS", 15, "bold"))  
        self.dropdown["menu"].config(font=("Comic Sans MS", 15, "bold"))
        
        self.step_entry = tk.Entry(self, font=("Comic Sans MS", 20), width=10)
        self.step_entry.grid(row=2, column=5,columnspan=3, sticky = "nsew")
        self.step_entry.insert(0, "Enter Step Count")
        self.step_entry.bind("<FocusIn>", self.clear_placeholder) # The event focusin describes when a user clicks on the entry and it automatically calls the clear placeholder function.
    
    # CLEARS EVERYTHING INSIDE THE ENTRY OBJECTS AND CALAENDER WHEN REPOENNING THE PAGE.
    def RefreshPage(self):
        self.step_entry.delete(0, tk.END) # DELETE ALL TEST ON THE ENTRY BOX FROM THE FIRST INDEX TILL THE ENDS AND ADD THE DEFAULT TEXT.
        self.step_entry.insert(0, "Enter Step Count")
        self.focus_set()
        
    
    # DELETES THE ETXT INSIDE THE ENTRY WIDGET WHEN IT IS CLICKED ON.
    def clear_placeholder(self, event): # Must pass through an "event" so that Tkinter does not raise an error.
        event.widget.delete(0, tk.END) # event.widget tells the program which entry was being clicked on
            # Delete from the first charachter till the last charachter
      
    def get_entry(self):
        MIN_STEPS = 0
        MAX_STEPS = 100000
        self.Steps = self.step_entry.get()
        self.DateObject = datetime.strptime(self.cal.get_date(), "%d-%m-%Y").date()
        self.hash_code = self.controller.database.hash_date(self.DateObject)
        self.DatePlain = self.DateObject.strftime("%d-%m-%Y")
       
        entry1 = (self.hash_code, self.Steps)
        entry2 = (self.hash_code,self.DatePlain, self.selected.get())
        self.selected_date = datetime.strptime(self.cal.get_date(), "%d-%m-%Y").date() # Converts the date from a string into an object of datetime which can be compared with the self.today which is already in the format and way it shoudl be.
        self.go = True
         
        if self.cal.get_date() == "":
            messagebox.showerror("Error", "Please Enter a Date!")
            self.go = False
        elif self.selected.get() not in self.acceptable_days:
            messagebox.showerror("Error", "Invalid Day Type!")
            self.go = False
        elif self.selected_date > self.today:
            messagebox.showerror("Error", "Date Is In The Future!")
            self.go = False
        try: # ENSURE THE STEPS ENTERED ARE REASLISTIC AND VALID.
            if int(self.Steps) >= MAX_STEPS or int(self.Steps) <= MIN_STEPS:
                messagebox.showerror("Error", "Step Count Not In Valid Range!")
                self.go = False
        except:
            messagebox.showerror("Error", "Invalid Step Count!")
            self.go = False

        if self.go == True:
            try:
                self.controller.database.AddDateType(entry2)
                self.controller.database.AddSteps(entry1)
            except sqlite3.IntegrityError: # IF THERE IS A DUPLICATE ENTRY THEN SQL LITE WILL CAUSE THIS WRROR.
                messagebox.showerror("Error", "This Date Already Has Data!")
          
# FINDS THE REGRESSION LINE (y = a + bx) TO USE IN GRAOH OUTPUT
# FINDS THE AVERAGE STEPS IN THE PREVIOUS PERIDO AND CURRENT PERIOD AND FINDS CHANGE
# FINDS CORRELATION USING PMCC
class Trends(tk.Frame):
    def __init__(self, holder, controller):
        super().__init__(holder)
        self.controller = controller
        self.acceptable_days = ("Workday", "Holiday", "All Days")
        
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
            
        Title = tk.Label(self, text="TRENDS", font=("Comic Sans MS", 30, "bold"))
        Title.grid(row=0, column=3,columnspan=3, sticky = "nsew")
        
        Menu_Button = tk.Button(self, text="MENU", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Menu))
        Menu_Button.grid(row=0, column=6)
        
        Instructions = tk.Label(self, text="Choose A Time Frame To See Trends:\n(PLEASE WAIT ATLEAST 6 SECONDS AFTER CHOOSING)", font=("Comic Sans MS", 20, "bold"))
        Instructions.grid(row=1, column=1,columnspan=3, sticky = "nsew")
        
        LastWeek_Button = tk.Button(self, text="LAST WEEK", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetEquation("LAST WEEK"))
        LastWeek_Button.grid(row=2, column=1)
        
        LastMonth_Button = tk.Button(self, text="LAST MONTH", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetEquation("LAST MONTH"))
        LastMonth_Button.grid(row=2, column=2)
        
        LastYear_Button = tk.Button(self, text="LAST YEAR", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetEquation("LAST YEAR"))
        LastYear_Button.grid(row=2, column=3)
        
        Last2Years_Button = tk.Button(self, text="LAST 2 YEARS", font=("Comic Sans MS", 15, "bold"),  width=20, height=3,  bg="#FFDAB9", command=lambda: self.GetEquation("LAST 2 YEARS"))
        Last2Years_Button.grid(row=2, column=4)
        
        self.graph_frame = tk.Frame(self)
        self.graph_frame.grid(row=6, column=0, columnspan=9, sticky="nsew")
        
        self.StepInfo = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.StepInfo.grid(row=3, column=0, columnspan=3, sticky="nsew")
        
        self.selected = tk.StringVar(self, "Select A Filter")
        
        self.dropdown = tk.OptionMenu(self, self.selected, *self.acceptable_days)
        self.dropdown.grid(row=2, column=6, sticky = "nsew")
        self.dropdown.config(font=("Comic Sans MS", 15, "bold"))  
        self.dropdown["menu"].config(font=("Comic Sans MS", 15, "bold"))
        
    # CLEARS THE GRAPH , RESETS THE DROPDOWN AND AND CLEARS THE OUTPUT TEXT WHEN THE PAGE IS REFRESHED.
    def RefreshPage(self):
        self.clear_graph()
        self.StepInfo.config(text="")
        self.selected.set("Select A Filter")
        
    
    def GetEquation(self, Time_Frame):
        self.Usable_array = [] # WILL STORE THE DATE IN FORM OF (STEPS, DATE)
        self.indexed_array = [] # STORES INDICES USED LATER FOR THE GRAPH PLOTTING
        steps_array = []
        date_array = []
        self.prev_mean = 0
        
        Days_In_Week = 7
        Days_In_Month = 30
        Days_In_Year = 365
        Days_In_Two_Years = 730

        if self.selected.get() == "Select A Filter": # CHECK THE USERS HAS SELECTED A DATE TYPE ELSE DONT DO ANYTHING.
            messagebox.showerror("Error", "Please select a date type before viewing trends.")
            return

        # GET ALL STEPS FROM THE DATABASE
        self.Data_array = self.controller.database.GetSteps()
        
        if Time_Frame == "LAST WEEK":
            time = Days_In_Week
        if Time_Frame == "LAST MONTH":
            time = Days_In_Month
        if Time_Frame == "LAST YEAR":
            time = Days_In_Year
        if Time_Frame == "LAST 2 YEARS":
            time = Days_In_Two_Years
        self.Time_Frame = Time_Frame
            
        self.Frame = time
        now = datetime.now()
        start_date = now - timedelta(days=time-1)
        
        prev_start = start_date - timedelta(days=time)
        prev_end = start_date
        previous_array = []
        
        
        # FOR EACH DATE IN THE TIMEFRAME FROM THE PREVIOUS TIME FRAME AND GET THE STEPS
        # IF NONE FOUND THEN IT STORES NONE
        current_date = start_date
        while current_date <= now:
            current_date_str = current_date.strftime("%d-%m-%Y")
            steps = None
            for index in range(len(self.Data_array)):
                self.DatePlain = self.Data_array[index][1]
                if self.DatePlain == current_date_str:
                    steps = self.Data_array[index][0]
            hashed_date = self.controller.database.hash_date(current_date)
            date_type = self.controller.database.GetDateType(hashed_date)
            filter_choice = self.selected.get()

            if filter_choice != "All Days" and date_type != filter_choice:
                steps = None

            new_array = (steps, current_date_str)
            self.Usable_array.append(new_array)
            current_date = current_date + timedelta(days=1)
        
        # DOES THE SAME FOR THE PREVIOUS PREVIOUS TIMEFRAME. SO IF LAST WEEK THEN IT STARTS FROM 2 WEEKS AGO AND CHECKS FOR THAT WEEK.
        current_date = prev_start
        while current_date <= prev_end: 
            current_date_str = current_date.strftime("%d-%m-%Y")
            steps = None
            for index in range(len(self.Data_array)):
                self.DatePlain = self.Data_array[index][1]
                if self.DatePlain == current_date_str:
                    steps = self.Data_array[index][0]         
                             
            hashed_date = self.controller.database.hash_date(current_date)
            date_type = self.controller.database.GetDateType(hashed_date)
            filter_choice = self.selected.get()

            if filter_choice != "All Days" and date_type != filter_choice:
                steps = None
                                 
            if steps is not None:   
                previous_array.append(steps)              
            current_date = current_date + timedelta(days=1)
        self.prev_mean = self.get_mean(previous_array)
        # GET MEAN FOR COMPARISON
        

        # SPLITS THE USABLE ARRAY INTO STEPS, DATES AND INDICES TO PLAT THE GRAPH AND CALCULATE REGRESSION LINE.
        for index in range (0,len(self.Usable_array)):
            steps_array.append(self.Usable_array[index][0])
            date_array.append(self.Usable_array[index][1])
            self.indexed_array.append(index)
        
        y_values = steps_array
        x_values_withoutNone = []
        y_values_withoutNone = []
        # MAKES CLEAN LISTS WITH NO NONE VALUES TO HELP DO REGRESSION CALCULATIONS AS THEY CAN WORK WITH NONE.
        for i in range(len(steps_array)):
            if steps_array[i] is not None:
                x_values_withoutNone.append(self.indexed_array[i]) 
                y_values_withoutNone.append(steps_array[i])
        
        # REGRESSION LINE CAN ONLY BE WORKED OUT IF THERE ATLEAT 2 POINTS ELSE IT CAN CAUSE DIVISION BY 0.
        if len(y_values_withoutNone) < 2:
            self.clear_graph()
            self.r = 0
            self.y_mean = self.get_mean(y_values_withoutNone)
            self.OutputResults(False, self.y_mean, self.prev_mean, self.r)
            return
        
        # IF THERE IS ENOUGH DATA THEN CALCULATE THE REGRESSION LINE, THE PMCC AND PLOT THE GRAPH AND OUTPUT DATA.
        if len(y_values_withoutNone) != 0:
            x_mean = self.get_mean(x_values_withoutNone)
            y_mean = self.get_mean(y_values_withoutNone)
            b = self.get_b(x_values_withoutNone, x_mean, y_values_withoutNone, y_mean)
            a = self.get_a(y_mean, x_mean, b)

            self.r = self.get_PMCC(x_values_withoutNone, y_values_withoutNone, x_mean, y_mean)
            self.y_mean = y_mean
            
            self.plot_graph(a, b, self.indexed_array, date_array, steps_array)

        else:
            self.clear_graph()
            graph = False
            self.r = 0
            self.OutputResults(graph, 0, self.prev_mean, self.r)
    
    # DELETES ALL GRAPHS TO REFRESH THE PAGE.
    def clear_graph(self):
        All_graphs = self.graph_frame.winfo_children()
        for widget in All_graphs:
            widget.destroy()
    
    # MEAN CALCULATED FOR THE PREVIOUS TIME FRAME AND THE PREVIOUS PREVIOUS TIME FRAME.
    def get_mean(self, values):
        self.values = []
        self.values = values
        total = 0
        
        if len(self.values) == 0:
            return 0
        
        for index in range (len(self.values)):
            total = total + self.values[index]
        mean = total / len(self.values)
        mean = round(mean,2)
       
        return mean
    
        
    # GeET TEH GRADIENT FOR THE REGRESSION LINE.
    def get_b (self, x_values, x_mean, y_values, y_mean):
        left = 0
        right = 0
        top = 0
        top_total = 0
        bottom = 0
        bottom_total = 0
        b = 0
        
        for index in range (len(x_values)):
            left = x_values[index] - x_mean
            right = y_values[index] - y_mean
            top = left * right
            top_total = top + top_total
            bottom = (x_values[index] - x_mean)**2
            bottom_total = bottom + bottom_total

        if bottom_total == 0:
            b = 0
            return b
        else:
            b = top_total / bottom_total
            b = round(b, 2)
            
        return b
    
    # GET THE Y INTERCEPT OF THE REGRESSION LINE.
    def get_a (self, y_mean, x_mean, b):
        
        a = y_mean - (b*x_mean)
        a = round(a,2)
    
        return a
    
    # GET PMCC (R VALUE) TO COMPARE WITH 0.7 AND SEE IF THERE IS A CORRELATION.
    def get_PMCC(self, x_values, y_values, x_mean, y_mean):
        total_numerator = 0.0
        denominator = 0.0
        total_bottomleft = 0.0
        total_bottomright = 0.0
        
        if len(x_values) != len(y_values) or len(x_values) < 2:
            return 0
        for index in range (len(x_values)):
            top_left = x_values[index] - x_mean
            top_right = y_values[index] - y_mean
            numerator = top_left * top_right
            total_numerator = total_numerator + numerator
            
            bottom_left = (x_values[index] - x_mean) **2
            total_bottomleft = total_bottomleft + bottom_left
            bottom_right = (y_values[index] - y_mean)**2
            total_bottomright = total_bottomright + bottom_right
            
            if total_bottomleft == 0 or total_bottomright == 0:
                return 0  
            denominator = (total_bottomleft * total_bottomright)**0.5
        
        if denominator == 0:
            return 0
        r = total_numerator / denominator
        return round(r, 2)
    
    
    def plot_graph(self, a, b, indexed_array, x_values, y_values):
        step = 1 # TELLS PROGRAME HOW MANY POINTS TO PLOT
                # DEFAULT SET TO EVRY POINT (EVERY 1NTH POINT)
        
        for widget in self.graph_frame.winfo_children(): # Deltes any previous graphs printed
            widget.destroy()
            
        fig, ax = plt.subplots(figsize=(13, 5)) #FIG IF OVERALL CONAINER FOR GRAPH FIGURE ADN AX IS THE PLOT AREA WHERE THE LINES ARE DRAWN.
        ax.scatter(x_values, y_values, color="blue", label="Points") # PLOT A SACTTER GRAPH

        x_line = np.linspace(min(indexed_array), max(indexed_array), 100) # Creates 100 equally spaced points from smallest and largest index point on x axis making the regression line plotted smoothly.
        y_line = a + b * x_line # Uses those values to generate line
        ax.plot(x_line, y_line, color="red", label=f"y = {a} + {b}x")

        ax.set_title("Regression Line of Steps")
        ax.set_xlabel("Date")
        ax.set_ylabel("Steps")
        
        if self.Frame > 364: # Finding how long the distance between plotted ppoints. If more than 364 then not every opoint can be shown.
            divider = 16  
            if len(indexed_array) // divider > 1:
                step = len(indexed_array) // divider 
                
        ax.set_xticks(indexed_array[::step]) #Use the every stepth value to visually plot
        ax.set_xticklabels(x_values[::step], rotation=30, ha="right")# Label for each plot
        ax.legend() # Will show the text on the side
        
        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)# converts the matplotlib figure into a tkinter one
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True) #RESIZE IST WITH THE CURRENT TKINTER WINDOW
        graph = True
        self.OutputResults(graph, self.y_mean, self.prev_mean, self.r)
    
    # OUTPUTS THE TEXT THAT GOES WITH THE GRAPH
    # CALCULATES THE MEAN CHANGE AND CHEKC HOW STEONG OR WEAK THE CORREALTION IS.
    def OutputResults(self, graph, mean, prev_mean, r):
        change = mean - prev_mean
        change = round(change)
        mean = round(mean)
        if change < 0:
            change = change * -1
        if self.r >= 0.7:
            c_type = "a strong positive"
        if self.r <= -0.7:
            c_type = "a strong negative"
        if self.r < 0.7 and self.r > 0:
            c_type = "a weak positive"
        if self.r > -0.7 and self.r < 0:
            c_type = "a weak negative"
        if self.r == 0:
            c_type = "No"
        if graph == True:
            self.StepInfo.config( text= f"\nYou walked an average of {mean}"
                                f"\nYour average change by {change} steps since {self.Time_Frame}"
                                f"\nYou had {c_type} correlation")
        else:
            self.StepInfo.config( text=f"There is not enough data for this time frame to output graph"
                                f"\nYou walked an average of {mean}"
                                f"\nYour average change by {change} since {self.Time_Frame}"
                                f"\nYou had {c_type} correlation")   
        

# PARENT CALSS OF GOALS AND SETTINGS AS THEY SHARE COMMON ATTRIVUTES AND MEHTHODS AS THEY BOTH DEAL WITH GOALS.
# ALSO HAS POLYMORPHISM AND OVERRIDING.
class BaseGoals(tk.Frame):              
    def __init__(self, holder, controller):
        super().__init__(holder)
        self.controller = controller
    
    # LOADS AND RETURNS THE WORKDAY AND HOLIDAY GOALS
    # ALSO TAKES CARE OF WHEN THERE IS NOTHIGN INSIDE OF THE TEXT FILE OR IF THERE IS SOMETHING MISSING.
    def LoadGoals(self):
        with open("goal_file.txt", "r") as f:
            lines = f.readlines()
            if lines:
                goal = lines[0].strip()
            else:
                goal = "Not Selected!"
        while len(lines) < 2:
            lines.append("Undefined")
        
        for index in range (0,2):
            if lines[index].strip() == "":
                lines[index] = "Undefined"      
        return lines
    
    def RefreshPage(self): # Used for polymorphism so that the programe is showing that the children of BaseGoals have a RefreshPage method but they will use it differently and if the method in the child classes fails then this one will be run.
        pass

# USES THE MEAN WORKDAY AND HILIDAY DATA TO COMPARE THE USERS PROGRESS TOWARDS GOALS AND SUGGESTS IMPORVEMENTS IF NEEDED TO CURRENT CHOSEN GOALS.
class Goals(BaseGoals):
    def __init__(self, holder, controller):
        super().__init__(holder, controller)
        self.controller = controller
        
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
            
            
        Title = tk.Label(self, text="GOALS", font=("Comic Sans MS", 30, "bold"))
        Title.grid(row=0, column=3,columnspan=3, sticky = "nsew")
                
        Menu_Button = tk.Button(self, text="MENU", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Menu))
        Menu_Button.grid(row=0, column=6)

        self.w_label = tk.Label(self, font=("Comic Sans MS", 25, "bold"))
        self.w_label.grid(row=1, column=1, columnspan=3)

        self.h_label = tk.Label(self, font=("Comic Sans MS", 25, "bold"))
        self.h_label.grid(row=1, column=5, columnspan=3)
                
        self.W_Info = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.W_Info.grid(row=3, column=2, sticky = "nsew")
        self.H_Info = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.H_Info.grid(row=6, column=2, sticky = "nsew")

    
    # LOADS THE GOALS AND MEANS FROM LAST 30 DAYS.
    # GETS THE DIFFERENCE IN THE GOALS AND THE PERFORMANCE.
    # OUTPUTS READING AND SUGGESTION TO IMCREASE GOLAS BY A MULTIPLE OF 1.2 IF EXCEEDING CURRENT GOAL.
    def RefreshPage(self):
        self.lines = self.LoadGoals()
        self.FullDataArray = self.GetUsableData()
        self.Work_mean, self.Holiday_mean = self.SeparateData(self.FullDataArray)
        Multiplier = 1.2
        
        self.w_label.config(text=f"Your Workday Goal Is {self.lines[0]}")
        self.h_label.config(text=f"Your Holiday Goal Is {self.lines[1]}")
        
        self.Work_difference = int(self.lines[0]) - self.Work_mean
        self.Hol_difference = int(self.lines[1]) - self.Holiday_mean
        
        if self.Work_difference < 0:
            self.Work_difference = self.Work_difference * -1
            self.NewWorkGoal = int(self.lines[0]) * Multiplier
            self.W_Info.config(text=f"On average you achieved your Workday goal by {self.Work_difference}\nYou should change your Workday goal to {int(self.NewWorkGoal)}")
        else:
            self.NewWorkGoal = int(self.lines[0]) * Multiplier
            self.W_Info.config(text=f"On average you missed your Workday goal by {self.Work_difference}")
            
        if self.Hol_difference < 0:
            self.Hol_difference = self.Hol_difference * -1
            self.NewHolGoal = int(self.lines[1]) * Multiplier
            self.H_Info.config(text=f"On average you achieved your Holiday goal by {self.Hol_difference}\nYou should change your Holiday goal to {int(self.NewHolGoal)}")
        else:
            self.H_Info.config(text=f"On average you missed your Holiday goal by {self.Hol_difference}")

    # GETS DATA OF THE LAST 30 DAYS OF STEP COUNT TO WORK OUT THE AVERAGE STEPS FOR COMAPRISON.
    def GetUsableData(self):
        self.Steps_array = self.controller.database.GetSteps()
        self.Date_array = self.controller.database.GetAllDates()
        self.days = 30
        self.Usable_array = []
        self.sanitised_array = []
        self.FullDataArray = []
        
        now = datetime.now()
        start_date = now - timedelta(days=self.days)
        
        # STARTS FROM THE FIRST DATE ONE MONTH AGO.
        # LOOPS TO GET ALL STEP DATA.
        current_date = start_date
        while current_date <= now:
            current_date_str = current_date.strftime("%d-%m-%Y")
            steps = None
            for index in range(len(self.Steps_array)):
                self.DatePlain = self.Steps_array[index][1]
                if self.DatePlain == current_date_str:
                    steps = self.Steps_array[index][0]
            new_array = (steps, current_date_str)
            self.Usable_array.append(new_array)
            current_date = current_date + timedelta(days=1)
        
        # ONLY PROGRESS DATA WHICH IS NOT NONE ELSE LEAVE IT OUT OF CALCUALTIONS.
        for i in range(len(self.Usable_array)):
            if self.Usable_array[i][0] is not None:
                self.sanitised_array.append(self.Usable_array[i])
        
        # USES ALL THE DATE ARRAY TO GET THE DATETYPE FOR ALL THE STEP DATA THAT IS USABLE IN THE LAST 30 DAYS.
        # THEN APPENDS IT INTO THE CURRENT STEPS TUPLE AND FORMS A NEW LIST ALTOGETHER.
        for k in range(len(self.sanitised_array)):
            for j in range (len(self.Date_array)):
                self.DatePlain = self.Date_array[j][0]
                if self.DatePlain == self.sanitised_array[k][1]:
                    self.FullDataArray.append(list(self.sanitised_array[k]) + [self.Date_array[j][1]])
        
        return self.FullDataArray
    
    # GETS WORKDAY AND HOLIDAY AVERAGES AND RETURNS THEM.
    def SeparateData(self, FullDataArray):
        self.FullDataArray = FullDataArray
        self.Work_total = 0
        self.Hol_total = 0
        self.WorkdayCount = 0
        self.HolidayCount = 0
        
        for index in range (len(self.FullDataArray)):
            if FullDataArray[index][2] == "Workday":
                self.Work_total += FullDataArray[index][0]
                self.WorkdayCount += 1
            elif FullDataArray[index][2] == "Holiday":
                self.Hol_total += FullDataArray[index][0]
                self.HolidayCount += 1
        if self.WorkdayCount > 0:
            self.Work_mean = self.Work_total // self.WorkdayCount
        else:
            self.Work_mean = 0
        if self.HolidayCount > 0:
            self.Holiday_mean = self.Hol_total // self.HolidayCount
        else:
            self.Holiday_mean = 0
        
        return self.Work_mean, self.Holiday_mean  
        
                
# USES BINARY SEARCH TO SEARCH THROUGH THE SORTED DATA USING MERGE SORT TO FIND THE DATE DESIRED.
class History(tk.Frame):
    def __init__(self, holder, controller):
        super().__init__(holder)
        self.controller = controller
        
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
            
        self.show = False   
        Title = tk.Label(self, text="HISTORY", font=("Comic Sans MS", 30, "bold"))
        Title.grid(row=0, column=3,columnspan=3, sticky = "nsew")
        
        Instrictions = tk.Label(self, text="Choose A Date To Check History:", font=("Comic Sans MS", 20, "bold"))
        Instrictions.grid(row=1, column=3,columnspan=3, sticky = "nsew")
        
        self.cal = Calendar(self, selectmode = 'day', year = self.controller.current_time.year, month = self.controller.current_time.month, day = self.controller.current_time.day, date_pattern='DD-MM-YYYY')
        self.cal.grid(row=2, column=1, columnspan=3, rowspan=3, sticky="nsew")
        
        Check_Button = tk.Button(self, text="Check Date", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.get_steps())
        Check_Button.grid(row=6, column=3, sticky = "nsew")
        
        Menu_Button = tk.Button(self, text="MENU", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Menu))
        Menu_Button.grid(row=0, column=6)
        
        self.Text1 = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.Text1.grid(row=2, column=4,columnspan=3)
        
        self.Date = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.Date.grid(row=2, column=6)
        
        self.Text2 = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.Text2.grid(row=3, column=5)
        
        self.Steps = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.Steps.grid(row=3, column=6)
        
        self.Text3 = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.Text3.grid(row=4, column=5)
        
        self.DateType = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.DateType.grid(row=4, column=6)
        
        self.Emoji = tk.Label(self, font=("Comic Sans MS", 20, "bold"))
        self.Emoji.grid(row=4, column=7)
    
    # CLEARS ALL LABELS PREVIOUSLY DISPLAYED
    # RESETS THE CALENDER TO POINT TO THE CURRENT DATE.
    def RefreshPage(self):
        if self.show:
            self.Text1.config(text="")
            
            self.Date.config(text="")
            
            self.Text2.config(text="")
            
            self.Steps.config(text="")
            
            self.Text3.config(text="")
            
            self.DateType.config(text="")
            
            self.Emoji.config(text="")
            self.show = False
        today = datetime.now()
        self.cal.selection_set(today)
        
    def get_steps(self):
        Value_array = self.controller.database.BinarySearch(self.cal.get_date())
        # GETS THE DATA FO THE DESIRED DATE USING BINARY SEARCH 
        if Value_array is None:
            messagebox.showerror("Error", "No Data Available For This Date!")
        else:
            # SPLITS UP THE DATA INTO INDIVIDUAL VALUES AND HASHES THE DATE TO GET THE DATE TYPE.
            self.steps = Value_array[0]
            self.date = Value_array[1]
            date_object = datetime.strptime(self.cal.get_date(), "%d-%m-%Y").date()
            hashed_date = self.controller.database.hash_date(date_object)
            Date_type = self.controller.database.GetDateType(hashed_date)
            self.OutputData(self.date, self.steps, Date_type)

    
    # OUTPUT THE DATA THAT HAS BEEN FOUND       
    def OutputData(self, date, steps, Date_type):
        self.steps = steps
        date = datetime.strptime(self.cal.get_date(), "%d-%m-%Y") # strftime takes object and turns into string STRPtime takes string and trusn into object 
        date = date.strftime("%d-%m-%Y") # Using an object makes it the wring format so must convery to a string
        
        self.show = True
        self.Text1.config(text="On The Date: ")
        self.Date.config(text=date)
        
        self.Text2.config(text="You Completed ")
        
        self.Steps.config(text= f"{self.steps} Steps!")
        
        self.Text3.config(text= "It was a ")
        
        self.DateType.config(text=Date_type)
        
        self.Emoji.config(text="😎")
        
# USES PRIORITY QUEUE TO ASSEMBLE AND CHOOSE QUOTES AND STORES TEH QUEUE AND ITS POINTERES IN A TEXTFILE TO ALLOW THE QUEUE TO STAY STORED ONCE THE PROGRAM IS CLOSED.
# GETS NEXT QUEUE IN QUEUE IF DATE HAS CHANGED.
# REBUILDS QUEUE IF ANY OF THE SITUATIONS OCCUR
class MentalHealth(tk.Frame):
    def __init__(self, holder, controller):
        super().__init__(holder)
        self.controller = controller
        self.Queue_Size = 7
        self.Queue = [None] * self.Queue_Size
        self.front = 0
        self.rear = -1
        self.Top_Priority = 1
        self.Second_Priority = 2
        
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
            
        Title = tk.Label(self, text="MENTAL HEALTH QUOTES", font=("Comic Sans MS", 30, "bold"))
        Title.grid(row=0, column=3,columnspan=3, sticky = "nsew")
        
        Menu_Button = tk.Button(self, text="MENU", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Menu))
        Menu_Button.grid(row=0, column=6)
        
        self.QuoteLabel = tk.Label(self, font=("Comic Sans MS", 40, "bold"), wraplength=1000, justify="center", fg="purple")
        self.QuoteLabel.grid(row=3, column=3,columnspan=3, sticky = "nsew")
    
    # USES TEMP REAR POINTER WHEN REBOOTING THE QUEUE FROM THE TEXT FILE TO PRESERVE TH EORIGINAL REAR POINTER.
    # ENQUEUES EMPTY AS WELL IF THERE IS NONE SAVED IN TEXT FILE TO SHOW THAT THE INDEX IF EMPTY IN THE QUEUE.
    def RefreshPage(self):
        self.TempRear = -1
        self.ResetPointers()
        Get = False
        with open("PriorityQueue.txt", "r") as f:
            lines = f.readlines()
            for line in lines[4:]:
                line = line.strip()
                if not line:   # skip empty lines
                    continue
                item = line.split(",")
            
            with open("PriorityQueue.txt", "r") as f:
                lines = f.readlines()
            SavedTopMood = lines[0].strip()
            SavedSecondMood = lines[1].strip()
            self.front = int(lines[2].strip())
            self.rear = int(lines[3].strip())
            for line in lines[4:]:
                a = [x.strip() for x in line.rsplit(",", 2)] # SPLIT ON LAST 2 ENCOUNTERS OF A COMMMA
                if a[0] != "None":
                    quote = a[0]
                    mood = a[1]
                    priority = a[2]
                    item = (quote, mood, int(priority))
                    self.EnqueueSaved(item)
                    self.OrderPriorityQueue()
                else:
                    self.EnqueueEmpty()
                    self.OrderPriorityQueue()
                
        # CHECKS THE MOODS AGAIN TO CHECK IF THEY HAVE CHANGD
        # IF THEY HAVE THEN THE QUEUE SHALL BE REBUILT AND STORED IN THE TEXT FILE.
        with open("Current_Mood.txt", "r") as f:
            lines = f.readlines()
            CurrentTopMood = lines[0].strip()
            CurrentSecondMood = lines[1].strip()
        if CurrentTopMood != SavedTopMood or CurrentSecondMood != SavedSecondMood:
            self.ResetPointers()
            self.LoadQuotesUsingMoods()
            Get = True
            with open("PriorityQueue.txt", "w") as f:
                f.write(f"{CurrentTopMood}\n")
                f.write(f"{CurrentSecondMood}\n")
                f.write(f"{self.front}\n")
                f.write(f"{self.rear}\n")
                for item in self.Queue:
                    if item:
                        f.write(f"{item[0]},{item[1]},{item[2]}\n")
        
        # CHECKS IF A NEW QUOTE IS NEEDED (IF DATE HAS CHANGED)
        if self.CheckIfDateChanged():
            Get = True
        else:
            self.GetQuoteOnDisplay()
        self.DisplayQuote(Get, CurrentTopMood, CurrentSecondMood)
    
    # GET THE NEXT QUOTE AND PRINT IT BUT IF THE QUEUE IS EMPTY AFTER THE DEQUEU MAKE SURE IT REVUILDS THE QUEUE FOR NEXT TIME BEFORE LEAVING.
    def DisplayQuote(self, Get, CurrentTopMood, CurrentSecondMood):
        TodaysDate = datetime.now().date().isoformat()
        count = 0
        counter = 0
        NoneInput = None
        MAX_Queue_Index = 6
        # IF A NEW QUOTE IS NEEDED THEN GET IS TRUE.
        if Get:
            item = self.dequeue()
            quote = item[0]
            if int(self.front) > int(self.rear): # MEANS QUEUE IS NOW EMPTY SO DO A REFILL OF QUOTES
                self.ResetPointers()
                self.LoadQuotesUsingMoods()
                with open("PriorityQueue.txt", "w") as f:            
                    f.write(f"{CurrentTopMood}\n")
                    f.write(f"{CurrentSecondMood}\n")
                    f.write(f"{str(self.front)}\n")
                    f.write(f"{str(self.rear)}\n")
                    for item in self.Queue:
                        # WRITE REVUILT QUEUE INTO THE TEXT FILE
                        if counter != MAX_Queue_Index:
                            if item is not None:
                                QuoteToUpload = item[0]
                                MoodToUpload = item[1]
                                PriorityToUpload = item[2]
                                f.write(f"{QuoteToUpload}, {MoodToUpload}, {PriorityToUpload}\n")
                            else:
                                f.write(f"{NoneInput}\n")
                        else: # ENSURE THAT THE LAST ITEM DOES NOT GET THE /N
                            if item is not None:
                                QuoteToUpload = item[0]
                                MoodToUpload = item[1]
                                PriorityToUpload = item[2]
                                f.write(f"{QuoteToUpload}, {MoodToUpload}, {PriorityToUpload}")
                            else:
                                f.write(f"{NoneInput}")          
                        counter = counter + 1
        else:
            quote = self.GetQuoteOnDisplay()
        self.QuoteLabel.config(text=f"TODAYS QUOTE:\n\n {quote}") #UPDATE QUOTE LABEL
        with open("Last_Quote_Date.txt", "w") as f: # UPDATE THE QUOTE FILE EVEN IF THE SAME QUOTE WAS USED.
            f.write(f"{TodaysDate}\n")
            f.write(f"{quote}")
        # SAVE CURRENT SATET OF QUEUE INTO THE FILE WITH POINTERS AND EVERYTHING
        with open("PriorityQueue.txt", "w") as f:            
            f.write(f"{CurrentTopMood}\n")
            f.write(f"{CurrentSecondMood}\n")
            f.write(f"{str(self.front)}\n")
            f.write(f"{str(self.rear)}\n")
            for item in self.Queue:
                if count != MAX_Queue_Index: # TO ENSURE THAT THERE IS NO \N AT THE END
                    try: # IF VALUE BEING ADDED IS NONE THEN TO AVOID ERRORS PROGRAM USES TRY EXCEPT.
                        if item[2] != self.Top_Priority or item[2] != self.Second_Priority:
                            QuoteToUpload = item[0]
                            MoodToUpload = item[1]
                            PriorityToUpload = item[2]
                            f.write(f"{QuoteToUpload}, {MoodToUpload}, {PriorityToUpload}\n")
                    except:
                        f.write(f"{NoneInput}\n")
                else:
                    try:
                        if item[2] != self.Top_Priority or item[2] != self.Second_Priority:
                            QuoteToUpload = item[0]
                            MoodToUpload = item[1]
                            PriorityToUpload = item[2]
                            f.write(f"{QuoteToUpload}, {MoodToUpload}, {PriorityToUpload}")
                    except:
                        f.write(f"{NoneInput}")         
                count = count + 1
                
    # RESETS THE QUEUE AND THE POINTERS
    def ResetPointers(self):
        self.Queue = [None] * self.Queue_Size
        self.front = 0
        self.rear = -1
    
    # CREATE THE QUEUE USING THE CURRENT MOODS USING THE ENQUEUE AND THE REAR POINTER
    def LoadQuotesUsingMoods(self):
        quotes = []
        Number_Of_Quotes = self.controller.database.GetQuoteCount()
        Moods = self.GetMoods()
        used_ids = []

        while len(quotes) < self.Queue_Size:
            NewID = random.randint(1, Number_Of_Quotes)
            if NewID not in used_ids:
                quote = self.controller.database.GetQuote(NewID)
                mood = self.controller.database.GetQuoteMood(NewID)
                if mood in Moods:
                    if mood == Moods[0]:
                        priority = self.Top_Priority
                    else:
                        priority = self.Second_Priority
                    item = (quote, mood.rstrip(), priority)
                    quotes.append(item)
                    used_ids.append(NewID)
        
        for item in quotes:
            self.enqueue(item)
            self.OrderPriorityQueue()
        
        return quotes
    
    #READS THE MOOD FILE
    def GetMoods(self):
        with open("Current_Mood.txt", "r") as m:
            Moods = m.readlines()

            return Moods # Returns moods as an array with the topmood first then second mood.
    
    # ADDS AN ITEM
    def enqueue(self, item):
        self.rear = int(self.rear) + 1
        if self.rear < len(self.Queue):
            self.Queue[self.rear] = item
    
    # ENQUEUE AN ITEM FROM FILE USING A TEMP REAR POINTER
    def EnqueueSaved(self, item):
        self.TempRear = self.TempRear + 1
        if self.TempRear < len(self.Queue):
            self.Queue[self.TempRear] = item
    
    # ENQUEUE A NONE ITEM FROM THE FILE
    def EnqueueEmpty(self):
        self.TempRear = self.TempRear + 1
        if self.TempRear < len(self.Queue):
            self.Queue[self.TempRear] = None
    
    # MAKE SURE THE TOP MOOD IN THE PRIORITY QUEUE IS GIVEN MOST PRIROTY AND ISORDER OT BE THE FIRST ITEMS IN THE QUEUE.
    # FINDS THE NEXT TOP PRIORITY AND PUTS IT IN THE INSERT POSITION
    def OrderPriorityQueue(self):
        InsertPosition = self.front  # where next P1 should go
        
        for j in range(len(self.Queue)):
            if self.Queue[j] == [None]:
                self.Queue[j] = None
        
        for i in range(self.front, self.rear + 1):
            #MAKE THE FUNCTION DEAL WITH BLANK SPACES.
            if InsertPosition <= self.rear and self.Queue[InsertPosition] is None:
                InsertPosition = InsertPosition + 1
            
            elif self.Queue[i] is None:
                continue
            
            elif int(self.Queue[i][2]) == self.Top_Priority:
                self.Queue[i], self.Queue[InsertPosition] = self.Queue[InsertPosition], self.Queue[i]
                InsertPosition = InsertPosition + 1
                
        return self.Queue

    # USES THE FRONT POINTER TO DEQUEUE AND TURN THAT INDEX INTO NONE ALSO INCREMENT FRONT POINTER    
    def dequeue(self):
        item = self.Queue[self.front]
        self.Queue[self.front] = None
        self.front = int(self.front) + 1
        
        return item
    
    # USES THE LAST USED DATE FROM TEXT FILE OF CURRENT QUOTE TO SEE IF THE QUOTE SHOULD BE CHANGED.
    def CheckIfDateChanged(self):
        today = datetime.now().date().isoformat()
        Last_used_date = self.CheckLastUsedDate()
        if Last_used_date == today:
            return False
        return True
   
   # RETURNS WHEN THE QUOTE WAS LAST USED ( WHEN IT WAS PUT ONTO THE SCREEN)
    def CheckLastUsedDate(self):
        with open("Last_Quote_Date.txt", "r") as m:
            data = m.readlines()
            date = data[0].strip()
            return date
    
    # GETS THE QUOTE CURRENTLY BEING USED.
    def GetQuoteOnDisplay(self):
        with open("Last_Quote_Date.txt", "r") as m:
            data = m.readlines()
            QuoteOnDisplay = data[1].strip()
            return QuoteOnDisplay

class Settings(BaseGoals):
    def __init__(self, holder, controller):
        super().__init__(holder, controller)
        self.controller = controller
        self.goal = ""
        self.moods = ["happy", "sad", "exhausted", "motivated"]
        
        for i in range (0,9):
            self.grid_columnconfigure(i, weight=1)  
            self.grid_rowconfigure(i, weight=1)
            
        Title = tk.Label(self, text="SETTINGS", font=("Comic Sans MS", 30, "bold"))
        Title.grid(row=0, column=3,columnspan=3, sticky = "nsew")
        
        Menu_Button = tk.Button(self, text="MENU", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.controller.show_frame(Menu))
        Menu_Button.grid(row=0, column=6)
        
            
        Instructions = tk.Label(self, text="Enter a Step Count Goal &\n Select Your Mood:", font=("Comic Sans MS", 25, "bold"))
        Instructions.grid(row=1, column=1,columnspan=2, sticky = "nsew")
        
        self.step_entry = tk.Entry(self, font=("Comic Sans MS", 20), width=10)
        self.step_entry.grid(row=6, column=2,columnspan=3, sticky = "nsew")
        self.step_entry.insert(0, "Enter Workday Goal")
        self.step_entry.bind("<FocusIn>", self.clear_placeholder) # The event focusin describes when a user clicks on the entry and it automatically calls the clear placeholder function.
        
        self.step_entry_Hol = tk.Entry(self, font=("Comic Sans MS", 20), width=10)
        self.step_entry_Hol.grid(row=5, column=2,columnspan=3, sticky = "nsew")
        self.step_entry_Hol.insert(0, "Enter Holiday Goal")
        self.step_entry_Hol.bind("<FocusIn>", self.clear_placeholder)
        
        self.lines = self.LoadGoals()
        Enter_W_Button = tk.Button(self, text="Enter Data", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.SetGoal(self.step_entry.get(), "Workday", self.lines))
        Enter_W_Button.grid(row=6, column=5, sticky = "nsew")
        
        Enter_H_Button = tk.Button(self, text="Enter Data", font=("Comic Sans MS", 15, "bold"), width=10, height=1,  bg="#D3D3D3", command=lambda: self.SetGoal(self.step_entry_Hol.get(), "Holiday", self.lines))
        Enter_H_Button.grid(row=5, column=5, sticky = "nsew")
                
        self.Work = tk.Label(self, font=("Comic Sans MS", 30, "bold"))
        self.Work.grid(row=3, column=2, sticky = "nsew")
        
        self.Hols = tk.Label(self, font=("Comic Sans MS", 30, "bold"))
        self.Hols.grid(row=4, column=2, sticky = "nsew")
        
        self.CurrentTopMoodLabel = tk.Label(self,text=f"Current Top Mood: {self.GetMood()[0]}",font=("Comic Sans MS", 16, "bold"))
        self.CurrentTopMoodLabel.grid(row=1, column=3, sticky = "nsew")
        
        self.SecondMoodLabel = tk.Label(self,text=f"Current Second Mood: {self.GetMood()[1]}",font=("Comic Sans MS", 16, "bold"))
        self.SecondMoodLabel.grid(row=1, column=5, sticky = "nsew")
        
        self.TopMood = tk.StringVar(self, "Select A Top Mood")
        self.TopDropdown = tk.OptionMenu(self,self.TopMood,*self.moods)
        self.TopDropdown.grid(row=3, column=3, sticky = "nsew")
        self.TopDropdown.config(font=("Comic Sans MS", 15, "bold"))  
        self.TopDropdown["menu"].config(font=("Comic Sans MS", 15, "bold"))
        
        self.SecondMood = tk.StringVar(self, "Select A Second Mood")
        self.SecondDropdown = tk.OptionMenu(self,self.SecondMood,*self.moods)
        self.SecondDropdown.grid(row=3, column=5, sticky = "nsew")
        self.SecondDropdown.config(font=("Comic Sans MS", 15, "bold"))  
        self.SecondDropdown["menu"].config(font=("Comic Sans MS", 15, "bold"))
        
        ChangeButton = tk.Button(self,text="Change", font=("Comic Sans MS", 15, "bold"), width=6, height=1,  bg="#D3D3D3", command=lambda: self.CheckMoodInput())
        ChangeButton.grid(row=3, column=6, sticky = "nsew")
    
    # RESETS THE LABELS TO DEFAULT STATE.
    def RefreshPage(self):
        self.lines = self.LoadGoals()
        self.Work.config(text=f"Current Workday Goal: {self.lines[0]}")
        self.Hols.config(text=f"Current Holiday Goal: {self.lines[1]}")
        
        self.step_entry.delete(0, tk.END) # DELETE ALL TEST ON THE ENTRY BOX FROM THE FIRST INDEX TILL THE ENDS AND ADD THE DEFAULT TEXT.
        self.step_entry.insert(0, "Enter Workday Goal")

        self.step_entry_Hol.delete(0, tk.END)
        self.step_entry_Hol.insert(0, "Enter Holiday Goal")
        self.focus_set() # REMOVES THE CURSOR FOCUS FROM THE SELECTED ENTRY BOX TO ALLOW THE TEXT TO FULLY REMOVE WHEN CLICKED UPON.
        
        self.TopMood.set("Select A Top Mood")
        self.SecondMood.set("Select A Second Mood")

        self.focus_set()
    
    # CLEAR THE TEXT WHEN THE ENTRY WIDGETS ARE CLICKED
    def clear_placeholder(self, event): 
        event.widget.delete(0, tk.END)
    
    # VALIDATE GOAL IS REASLISTIC AND SAVED GOAL TO FILE AND ALSO UPDATE THE LABELS.
    def SetGoal(self, step_entry, goal_day, lines):
        go = False
        MAX_Steps = 100000
        MIN_Steps = 10000
        try:
            if int(step_entry) >= MAX_Steps or int(step_entry) <= MIN_Steps:
                messagebox.showerror("Error", "One Or More Goals Not In Valid Range of More than 10,000 or less than 100,000!")
                self.go = False
            else:
                go = True
        except:
            messagebox.showerror("Error", "Invalid Goal!")
        if goal_day == "Workday" and go == True:
            lines[0] = str(step_entry)
            self.Work.config(text=f"Current Workday Goal: {lines[0]}")
            self.Work.grid(row=3, column=2, sticky = "nsew")
            
        elif goal_day == "Holiday" and go == True:
            lines[1] = str(step_entry)
            self.Hols.config(text=f"Current Holiday Goal: {lines[1]}")
            self.Hols.grid(row=4, column=2, sticky = "nsew")
        
        with open("goal_file.txt", "w") as f:
            f.write(lines[0].strip() + "\n")
            f.write(lines[1].strip() + "\n")
   
    
    # VALIDATE MOODS ARE NOT EMPTY OR THE SAME.
    def CheckMoodInput(self):
        TopMood = self.TopMood.get()
        SecondMood = self.SecondMood.get()
    
        if TopMood == "Select A Top Mood" or SecondMood == "Select A Second Mood":
            messagebox.showerror("Error", "Ensure BOTH Top Mood and Second Mood are filled out before continuing!.")
            return
        
        if TopMood == SecondMood:
            messagebox.showerror("Error", "Top Mood And Second Mood Can't Be The Same!")
            return
        self.SaveMood(TopMood, SecondMood)
        return
    
    # WRITES THH MOODS TO THE FILE. ALSO UPDATES LABELS.
    def SaveMood(self, TopMood, SecondMood):
        with open("Current_Mood.txt", "w") as f:     #opens and overrides the file. creates one if not exist
            f.write(f"{TopMood}\n")
            f.write(f"{SecondMood}\n")
        self.CurrentTopMoodLabel.config(text=f"Current Top Mood: {TopMood}")
        self.SecondMoodLabel.config(text=f"Current Second Mood: {SecondMood}")
    
    # READS THE MOOD FILE.
    def GetMood(self):
        with open("Current_Mood.txt", "r") as m:
            Moods = m.readlines()
            return Moods

    
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Step Tracking App")
        self.geometry("2000x2000")
        holder = tk.Frame(self) # HOLDS ALL PAGES IN ONE CONTAINER
# tkRaise requires all child widgets to be under one parent widget to be able to raise them.
# Creates an object of holder which is a parent frame and tk.Frame is a parent class for the child classes.
        self.database = Database()
        self.current_time = datetime.now()
        
        holder.pack(fill="both", expand=True)
        holder.grid_rowconfigure(0, weight=1)
        holder.grid_columnconfigure(0, weight=1) # Allows the child widgets placed inside parent holder widget to expand
        self.pages = {}
        
        for Frames in (Menu, Leaderboard, EnterSteps, Settings, MentalHealth, History, Trends, Goals):
            page = Frames(holder, self)
            self.pages[Frames] = page # Creates a frame for all of these pages and stores them in a dictionary
            page.grid(row=0, column=0, sticky="nsew")
            page.lower()
            
        self.show_frame(Menu)
        
    def show_frame(self, page_class):
        page = self.pages[page_class]
        if hasattr(page, "RefreshPage"): # Checks if the page class chosen has the method of Refresh page and if it does then it refreshes the page.
            page.RefreshPage()
        page.tkraise()
        
      
class Database():
    def __init__(self):
        self.db = sqlite3.connect("Database.db")
        self.cursor = self.db.cursor()
        self.cursor.execute("PRAGMA foreign_keys = ON;")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS StepData(DateHash TEXT PRIMARY KEY, StepCount INTEGER, FOREIGN KEY (DateHash) REFERENCES DateData(DateHash));")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS DateData(DateHash TEXT PRIMARY KEY, DatePlain TEXT, DateType TEXT);")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS Quotes(id INTEGER PRIMARY KEY AUTOINCREMENT, Quote TEXT, Mood TEXT);")
        self.db.commit()
    
    # CREATES UNIQUE ID FOR DATES SO IT CAN BE A PRIMARY KEY. USES SALTING AND HAS ONE WAY FUCNITON WHICH IS NEVER REVERSED.
    def hash_date(self, key):
        self.key = key
        self.total = 0
        self.key = key.strftime("%d%m%Y") # A method of datetime library used to convert the time or date from an object into a string
        self.salts = ("f7H!a", "qP2@b", "lM9#c", "wT3$d", "zK6%e", "vB1^f", "nR8&g", "yC4*h", "oD0(i", "tX5)j")
        ModuloConstant = 10
        
        # ADD UP ALL VALUES IN THE DATE 
        for i in range (len(self.key)):
            self.total = int(self.key[i]) + self.total
        
        # FIND THE SALT TO USE USING MODULUS WHICH ALWAYS GIVE VALUE BETWEEN 0 TO 9.
        self.index = self.total % ModuloConstant
        
        # APPENDS ASCII VALUE OF EACH CHARAHCTER TO THE END OF THE KEY.
        for ch in self.key:
            self.ASCII = ord(ch)
            self.key = self.key + str(self.ASCII)
        
        # THEN COMBINES THEM ALL TOGETHER.
        self.hash_code = self.salts[self.index] + self.key + str(self.total)
        return self.hash_code
    
        
    def AddSteps(self, entry1):
        self.cursor.execute("INSERT INTO StepData (DateHash, StepCount) VALUES (?,?)", entry1)
       # self.cursor.execute("DELETE from StepData")
        self.db.commit()
    
    # INSERT STEPS INTO STEPDATA TABLE
    def AddDateType(self, entry2):
        self.cursor.execute("INSERT INTO DateData (DateHash, DatePlain, DateType) VALUES (?,?,?)", entry2)
       # self.cursor.execute("DELETE from DateData")
        self.db.commit()
    
    # SEARCH DATABASE DATES FOR DESIRED DATE USING DIVIDE AND CONQUER.
    def BinarySearch(self, desired_date):
        self.Data_tuple = self.GetSteps()
        #self.Data_tuple = self.MergeSort(self.Data_tuple)
        Data_array = []
        temp_array = []
        found = False
        desired_date = datetime.strptime(desired_date, "%d-%m-%Y")
        Halver = 2
        
        for data in range (0, len(self.Data_tuple)):
            self.DatePlain = self.Data_tuple[data][1]
            temp_array.append((self.Data_tuple[data][0], self.DatePlain))
            
            # TAKES ALL STEPS AND DATES FORM THE ARRAY AND CONVERTS DATE SINTO OBJECT OF DATE TIME TO ALLOW COMPARISONS AND STORE IN DATA ARRAY.
            steps = temp_array[data][0]
            date = temp_array[data][1]
            date_object = datetime.strptime(date, "%d-%m-%Y")
            Data_array.append((steps, date_object))
        
        # SORT THE ARRAY BASED ON THE DATE.
        Data_array = self.MergeSort(Data_array)
        
        # BINARY SEARCH TO KEEP GOING UNTIL THE ITEM IS NOT FOUND AND THE STAR INDEX IS NOT INFRON TOF THE END ONE.
        start = 0
        end = len(Data_array) - 1
                
        while found != True and start <= end:

            mid_index = (start + end) // Halver
            mid_value = Data_array[mid_index][1]
            
            if mid_value == desired_date:
                found = True
                result = Data_array[mid_index]
                return result
            elif desired_date > mid_value:
                start = mid_index + 1
            elif desired_date < mid_value:
                end = mid_index - 1
        
        return None
    
    # SORTS BY STEPS OR DATE DEPENDING ON WHAT IS GIVEN FROM DIFFERENT FUNCTIONS IN THE PROGRAM.
    def MergeSort(self, steps): # Cant use self attributes beacsue the recursion resets the variables and "forgets" the earlier lists set in self.steps which are needed to backtrack on when one set of steps are sorted. Using local variables allows the different lists to be saved.
        halver = 2
        # CHECKS IF SORTING NEEDED 
        if len(steps) > 1: # Each recursion of MergeSort() has its own stack frame with local variables which can have different valules. Using self means they all refer ot the same attribute.
            mid = len(steps) // halver # SPLITS INTO THE LEFT SIDE AND RIGHT SIDE
            left_side = steps[:mid]
            right_side = steps[mid:]
            # WHEN THE DATES ARE BEING SORTED THEN CHOICE IS 1 AND ELSE IT IS 0 AS THAT IS HOW THE LISTS STORE THE DATA TO BE SORTED WHEN PASSED INTO THE FUNCTION.
            if isinstance(steps[0][1], datetime):
                choice = 1
            else:
                choice = 0
            
            self.MergeSort(left_side)  # Keep looping until the left and right a single numebrs
            self.MergeSort(right_side) # Leftside takes priority 
            
            
            left = 0
            right = 0
            main = 0
            
            # RUNS UNTIL BOTH SIDES ARE EMPTY
            # MERGES BOTH SIDES AND COMPARES LEFT ELEMENT WITH RUGHT
            # IF ITEM IS SMALLER THEN THE ITEM IS ADDED INTO THE STEOS LIST AND THE SIDE WHICH THE ITEM THAT WAS TAKEN FROM THE POINTER MOVES FORWARD( LEFT OR RIGHT)
            # MAIN MOVES POINTER OF THE MAIN LIST (STEPS)
            while left < len(left_side) and right < len(right_side):
                if left_side[left][choice] < right_side[right][choice]:
                    steps[main] = left_side[left]
                    left = left + 1
                else:
                    steps[main] = right_side[right]
                    right = right + 1
                main = main + 1
            
            # COPY THE LEFTOEVERS FROM THE LEFT HALF
            while left < len(left_side):
                steps[main] = left_side[left]
                left = left + 1
                main = main + 1
            
            # COPY THE LEFTOVERS FROM THE RIGHT HALF
            while right < len(right_side):
                steps[main] = right_side[right]
                right = right + 1
                main = main + 1
            # MOVE ONTO NEXT CALL OF MERGESORT()   
        return steps
    
    # GETS THE STEP COUNT DATE IN STRING AND HASHED DATE   
    def GetSteps(self):
        self.Steps_array = []
        self.Data_array = []
        self.cursor.execute("""SELECT StepData.StepCount, DateData.DatePlain, StepData.DateHash FROM StepData JOIN DateData USING (DateHash);""")
        self.results = self.cursor.fetchall()

        for index in range (0,len(self.results)):
            self.Data_array.append(self.results[index])
    
        return self.Data_array
        
    # RETURNS DATETYPE FOR GIEVN HASHED DATE AND UNKNOWN IF IT NOT FOUND
    def GetDateType(self, hashed_date):
        self.Date_type = ""
        self.cursor.execute("SELECT DateType FROM DateData WHERE DateHash = ?", (hashed_date,))
        self.Date_type = self.cursor.fetchone()
        
        if self.Date_type is None:
            return "Unknown"
        else:
            return self.Date_type[0]

    # RETURN ALL DATES AND TYPES FOR ALL RECORDS IN DATE TABLE.
    def GetAllDates(self):
        self.Date_array = []
        self.cursor.execute("SELECT DatePlain, DateType FROM DateData;")
        self.results = self.cursor.fetchall()

        for index in range (0,len(self.results)):
            self.Date_array.append(self.results[index])
    
        return self.Date_array
    
    # GET TOTOAL QUOTE NUMEBER (FIXED GENERALLY)    
    def GetQuoteCount(self):
        self.cursor.execute("SELECT COUNT(*) FROM Quotes")
    
        return self.cursor.fetchone()[0] # Returns the number of records
    
    # GETS THE QUOTES ID NUMEBR TO USE WHEN LOADING QUOTES
    def GetQuote(self, ID):
        self.cursor.execute("SELECT Quote FROM Quotes WHERE id = ?;", (ID,))
        result = self.cursor.fetchone()
        
        return result[0]
    
    # GET ALL THE QUOTES 
    def GetAllQuotes(self):
        self.cursor.execute("SELECT Quote, Mood FROM QuoteData);")
        results = self.cursor.fetchall()
        return results
    
    # GET THE MOOD OF A QUOTE USED WHEN CREATING QUEUE FOR QUOTES
    def GetQuoteMood(self, ID):
        self.cursor.execute("SELECT Mood FROM Quotes WHERE id = ?;", (ID,))
        result = self.cursor.fetchone()
        return result[0]
    
    # RUN ONCE WHEN ADDING THE QUOTE DATA FROM TEXT FILE INTO THE DATABASE.
    def AddQuoteData(self):
        with open("Quotes.txt", "r") as q:
            for line in q:
                quote, mood = line.rsplit(',', 1)
                self.cursor.execute("INSERT INTO Quotes (Quote, Mood) VALUES (?,?)", (quote, mood,)) # No id needed as it is already set to auto increment so it
                                                                                    # will be updates automatically when a quote in entered.
        self.db.commit()
    
    # GNERATES THE STEP DATA FOR ALL THE DATES FOR PAST 2 YEARS. 
    def GenerateStepAndDateFile(self):
        days = 730
        MIN_Workday = 10000
        MAX_Workday = 50000
        MIN_Holiday = 6000
        MAX_Holiday = 20000
        start_date = datetime.now().date() - timedelta(days=days-1) # Find the intial date to start the loop
        with open("StepAndDateData.txt", "w") as f:
            for i in range(days):
                current_date = start_date + timedelta(days=i) # Add 1 day for every loop as i increments by 1 each time
                StringDate = current_date.strftime("%d-%m-%Y")

                if current_date.weekday() >= 5: # Days 5 and 6 point to a weekend so a holiday
                    DateType = "Holiday"
                    steps = random.randint(MIN_Holiday, MAX_Holiday) 
                else:
                    DateType = "Workday"
                    steps = random.randint(MIN_Workday, MAX_Workday) # More active on a workday

                f.write(f"{StringDate},{DateType},{steps}\n")
                
    # RUN ONCE WHEN ADDING THE STEP AND DATE DATA FROM TEXT FILE INTO THE DATABASE.    
    def GetDataFromFile(self):
        with open("StepAndDateData.txt", "r") as q:
            for line in q:
                self.PlainDate, self.DateType, self.Steps = line.strip().split(",")
                self.DateObject = self.strptime(self.PlainDate, "%d-%m-%Y")
                self.HashedDate = self.hash_date(self.DateObject)
                self.AddDateType((self.HashedDate, self.PlainDate, self.DateType))
                self.AddSteps((self.HashedDate, int(self.Steps)))
    

app = App()
app.mainloop()