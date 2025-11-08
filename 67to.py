#GUI windows
"""
from tkinter import *
# widgets = GUI elements. buttons, text boxes, labels, images
# windows = serves as a container to hold or contain these widgets

window = Tk() # instantiate an instance of a window
window.geometry("420x420")
window.title("Bro Code first GUI program")
icon = PhotoImage(file='img.png')
window.iconphoto(True,icon)
window.config(background="#5cf3ff")

window.mainloop() #place window on computer screen. listen for events
"""

#labels = an area widget that holds text and/or an image within a window
"""
from tkinter import *
window = Tk()

photo = PhotoImage(file='img.png')
label = Label(window,
              text="Hello World",
              font=('Arial',40,'bold'),
              fg='#00FF00',
              bg='black',
              bd='10',
              relief=RAISED,
              padx=20,
              pady=20,
              image=photo,
              compound='bottom')
label.pack()

window.mainloop()
"""

#button = you click it , then it does stuff
"""
from tkinter import *
count = 0
def click():
    global count
    count+=1
    print(count)

window = Tk()

photo = PhotoImage(file='img.png')
button = Button(window,
                text="click me!",
                command=click,
                font=("Comic Sans",30),
                fg="#00FF00",
                bg="black",
                activeforeground="#000",
                activebackground="#00FF44",
                state=ACTIVE,
                padx=20,
                pady=20,
                image=photo,
                compound='bottom'
                )
window.geometry("420x420")
button.pack()

window.mainloop()
"""

# entry window = textbox that accepts a single line of user input
"""
from tkinter import *
def submit():
    username = entry.get()
    print("Hello " +username)
def delete():
    entry.delete(0,END)

def backspace():
    entry.delete(len(entry.get())-1, END)


window = Tk()

entry = Entry(window,
              font=("Arial",50),
              fg="#00ff00",
              bg="black",
              )
#entry.insert(0, 'Rakib')
#entry.config(state=DISABLED)
#entry.config(show="*")

entry.pack(side=LEFT)

submit_button = Button(window,text="submit",command=submit)
submit_button.pack(side=RIGHT)

delete_button = Button(window,text="delete",command=delete)
delete_button.pack(side=RIGHT)

backspace_button = Button(window,text="backspace",command=backspace)
backspace_button.pack(side=RIGHT)

window.mainloop()
"""

#Check Button
"""
from tkinter import *
def display():
    if(x.get()==1):
        print("You agree!")
    else:
        print("you don't agree :(")

window = Tk()

x = IntVar()

photo = PhotoImage(file='img.png')
check_button = Checkbutton(window,
                           text="I agree to something",
                           variable=x,
                           onvalue=1,
                           offvalue=0,
                           command=display,
                           font=('Arial',20),
                           fg="#00ff00",
                           bg="black",
                           activeforeground="#fff000",
                           activebackground="black",
                           padx="25",
                           pady="10",
                           image=photo,
                           compound='left')
check_button.pack()
window.mainloop()
"""

#Radio Button
"""
from tkinter import *

def order():
    if(x.get()==0):
        print('you ordered pizza!')
    elif(x.get()==1):
        print('you ordered hamburger!')
    elif (x.get() == 2):
        print('you ordered hotdog;1')
    else:
        print("huh?")


food = ["pizza","hamburger","hotdog"]

window = Tk()

pizzaImage = PhotoImage(file='img.png',width=100,height=100)
hamburgerImage = PhotoImage(file='img.png',width=100,height=100)
hotdogImage = PhotoImage(file='img.png',width=100,height=100)
foodImages = [pizzaImage,hamburgerImage,hotdogImage]

x = IntVar()
for index in range(len(food)):
    radiobutton = Radiobutton(window,
                              text=food[index],  #adds text to radio buttons
                              variable=x,        #groups radiobuttons together if they share the same variable
                              value=index,       #assigns each radiobutton a different value
                              padx = 25,         #adds padding on x-axis
                              font=("Impact",50),
                              image = foodImages[index], #adds image to radiobutton
                              compound='left', #adds image & text (left-side)
                              indicatoron=0,   #eliminate circle indicators
                              width=450,      #sets width of radio buttons
                              command=order    #set command of radiobutton to function
                              )
    radiobutton.pack(anchor=W)

window.mainloop()
"""

# Scale in Python
"""
from tkinter import *
def submit():
    print("The temperature is: "+ str(scale.get())+" degree C")

window = Tk()

hotImage = PhotoImage(file='img.png')
hotLabel = Label(image=hotImage)
hotLabel.pack()

scale = Scale(window,
              from_=100,
              to=000,
              length=500,
              orient=VERTICAL,   #orindtation of scale
              font=('Consleas',20 ),
              tickinterval=10,   #adds numeric indicators  for  value
              #showvalue=0,      #hide current value
              resolution=5,      #increment of slider
              troughcolor='#69EAFF',
              fg='#FF1C00',
              bg='#111'
              )
scale.set(((scale['from']-scale['to'])/2)+scale['to'])
scale.pack()

button = Button(window,text='submit',command=submit)
button.pack()

window.mainloop()
"""

# listbox = A listing of selectable text items within it's own container
"""
def submit():

    food = []
    for index in listbox.curselection():
        food.insert(index,listbox.get(index))
    print("You have ordered: ")
    # print(listbox.get(listbox.curselection())) #for single select
    for index in food:
         print(index)
def add():
    listbox.insert(listbox.size(),entryBox.get())
    listbox.config(height=listbox.size())

def delete():
    for index in reversed(listbox.curselection()):
        listbox.delete(index)
    #listbox.delete(listbox.curselection()) #for single select
    listbox.config(height=listbox.size())

from tkinter import *

window = Tk()

listbox = Listbox(window,
                  bg="#f7ffde",
                  font=("Constantia",35),
                  width=12,
                  selectmode=MULTIPLE
                  )
listbox.pack()

listbox.insert(1,'pizza')
listbox.insert(2,'pasta')
listbox.insert(3,'garlic bread')
listbox.insert(4,'soup')
listbox.insert(5,'salad')

listbox.config(height=listbox.size())

entryBox = Entry(window)
entryBox.pack()

submitButton= Button(window,text="submit",command=submit)
submitButton.pack()

addButton= Button(window,text="add",command=add)
addButton.pack()

deleteButton= Button(window,text="delete",command=delete)
deleteButton.pack()

window.mainloop()
"""

# messagebox
"""
from tkinter import *
from tkinter import messagebox
def click():
    messagebox.showinfo(title='This is an info message box',message='You are a person')
    messagebox.showwarning(title='WARNING!', message='You have A VIRUS!!!')
    messagebox.showerror(title='ERROR!', message='something went wrong :(')

    if messagebox.askokcancel(title='ask ok cancel', message='Do you want to do the thing?'):
        print('You did a thing!')
    else:
        print('You canceled a thing! :(')
    if messagebox.askretrycancel(title='ask retry cancel', message='Do you want to retry the thing?'):
        print('You retried a thing!')
    else:
        print('You canceled a thing! :(')
    if messagebox.askyesno(title='ask yes or no', message='Do you like cake?'):
        print('I like cake too !)')
    else:
        print('Why do you not like cake? :(')

    answer = messagebox.askquestion(title='ask question', message='Do you Like pie?')
    if(answer== 'yes'):
        print('I like pie too !)')
    else:
         print('Why do you like pie? :(')

    answer = messagebox.askyesnocancel(title='Yes no cancel',message='Do you like to code',icon="error")
    if(answer==True):
        print("You like to code :)")
    elif(answer==False):
        print("Then why are you watching a video on coding? ")
    else:
        print("You have dodged the question")


window = Tk()

button = Button(window,command=click,text='click me')
button.pack()

window.mainloop()
"""

#colorchooser
"""
from tkinter import *
from tkinter import colorchooser #submodule

def click():
    #color = colorchooser.askcolor()
    #print(color)
    #colorHex = color[1]
    #print(colorHex)
    #window.config(bg=colorHex)  #change background color
    #print(colorHex)
    window.config(bg=colorchooser.askcolor()[1])

window = Tk()
window.geometry("420x420")
button = Button(text='click me', command=click)
button.pack()
window.mainloop()
"""

# text widget = functions like a text area, you can enter multiple line of text
"""
from tkinter import *
def submit():
    #input = text.get("1.0",END)
    #print(input)
    print(text.get("1.0",END))

window = Tk()
text = Text(window,
            bg="light yellow",
            font=("Ink free",25),
            height=8,
            width=20,
            padx=20,
            pady=20,
            fg='purple',)
text.pack()
button = Button(window,text="submit", command=submit)
button.pack()
window.mainloop()
"""

# filedialog
# open a file
"""
from tkinter import *
from tkinter import filedialog
def openFile():
    filepath = filedialog.askopenfilename()
    file = open(filepath,'r')
    print(file.read())
    file.close()


window = Tk()
button = Button(text="Open",command=openFile)
button.pack()
window.mainloop()
"""

# filedialog
# save a file
"""
from tkinter import *
from tkinter import filedialog


def saveFile():
    file = filedialog.asksaveasfile(initialdir="",
                                    defaultextension='.txt',
                                    filetypes=[
                                        ("Text file",".txt"),
                                        ("HTML file", ".html"),
                                        ("ALL files", ".*"),
                                    ])
    if file is None:
        return 
    filetext = str(text.get(1.0,END))
    #filetext = input("Enter some text I guess: ")
    file.write(filetext)
    file.close()
window = Tk()
button =Button(text="save",command=saveFile)
button.pack()
text = Text(window)
text.pack()
window.mainloop()
"""

#menubar
"""
from tkinter import *

def openFile():
    print("File has been oppend!")
def saveFile():
    print("File has been saved!")
def cut():
    print("You cut some text!")
def copy():
    print("You copied some text!")
def paste():
    print("you pasted some text!")


window = Tk()

openImage = PhotoImage(file="img.png",width=20,height=20)
saveImage = PhotoImage(file="img.png",width=20,height=20)
exitImage = PhotoImage(file="img.png",width=20,height=20)

menubar = Menu(window)
window.config(menu=menubar)


fileMenu = Menu(menubar,tearoff=0,font=("MV B0li",15))
menubar.add_cascade(label="File",menu=fileMenu)
fileMenu.add_command(label="Open",command=openFile,image=openImage,compound='left')
fileMenu.add_separator()
fileMenu.add_command(label="Save",command=saveFile,image=saveImage,compound='left')
fileMenu.add_separator()
fileMenu.add_command(label="Exit",command=quit,image=exitImage,compound='left')

editMenu = Menu(menubar,tearoff=0,font=("MV B0li",15))
menubar.add_cascade(label="Edit",menu=editMenu)
editMenu.add_command(label="Cut",command=cut)
editMenu.add_command(label="Copy",command=copy)
editMenu.add_command(label="Paste",command=paste)


window.mainloop()
"""

#frame = a rectangular container to group and hold widgets
"""
from tkinter import *

window=Tk()

frame = Frame(window,bg="pink",bd=5,relief=SUNKEN)
frame.place(x=640,y=300)

Button(frame,text="W",font=("Consolas",25),width=3).pack(side=TOP)
Button(frame,text="A",font=("Consolas",25),width=3).pack(side=LEFT)
Button(frame,text="S",font=("Consolas",25),width=3).pack(side=LEFT)
Button(frame,text="D",font=("Consolas",25),width=3).pack(side=LEFT)

window.mainloop()
"""

#create new window
"""
from tkinter import *

def create_window():
    new_window = Tk()        #Toplevel() = new window 'on top' of other windows. linked to a 'bottom'
    new_window.geometry("420x420")
                             # Tk() = new independent window
    old_window.destroy()     #close out of old window
old_window = Tk()
old_window.geometry("420x420")

Button(old_window,text="create new window",command=create_window).pack()

old_window.mainloop()
"""

#separate tab
"""
from tkinter import *
from tkinter import ttk

window = Tk()

notebook = ttk.Notebook(window)    #widget that manages a collection of windows of windows/displays

tab1 = Frame(notebook)             #new frame for tab1
tab2 = Frame(notebook)             #new frame for tab2

notebook.add(tab1,text="Tab 1")
notebook.add(tab2,text="Tab 2")
notebook.pack(expand=True,fill="both")         #expend = expand to fill any space not otherwise used
                                               # fill = fill space on x and y axis
Label(tab1,text="Hello, this is tab#1",width=50,height=25).pack()
Label(tab2,text="Hello, this is tab#2",width=50,height=25).pack()

window.mainloop()
"""

#grid() = geometry manager that organizes widgets in a table-like structure in a parent
"""
from tkinter import *

window = Tk()
window.geometry("420x420")

titleLabel = Label(window,text="Enter your info",font=("Arial",25)).grid(row=0,column=0,columnspan=2)

firstNameLabel = Label(window,text="First name: ",fg="green").grid(row=1,column=0)
firstNameEntry = Entry(window,bg="aqua").grid(row=1,column=1)
lastNameLabel = Label(window,text="Last name: ",fg="green").grid(row=2,column=0)
lastNameEntry = Entry(window,bg="aqua").grid(row=2,column=1)
emailLabel = Label(window,text="Email: ",fg="green").grid(row=3,column=0)
emailEntry = Entry(window,bg="aqua").grid(row=3,column=1)

submitButton = Button(window,text="Submit").grid(row=4,column=0,columnspan=2)


window.mainloop()
"""

#progress bar
"""
from tkinter import *
from tkinter.ttk import *
import time

def start():
    GB = 55
    download = 0
    speed = 1
    while(download<GB):
        time.sleep(0.1)
        bar['value']+=(speed/GB)*100
        download+=speed
        percent.set(str(int((download/GB)*100))+"%")
        text.set(str(download)+"/"+str(GB)+" GB completed")
        window.update_idletasks()

window = Tk()
percent = StringVar()
text = StringVar()

bar = Progressbar(window,orient=HORIZONTAL,length=300)
bar.pack(pady=10)

percentLabel = Label(window,textvariable=percent).pack()
taskLabel = Label(window,textvariable=text).pack()

button = Button(window,text="download",command=start).pack()

window.mainloop()
"""

# canvas = widget that is used to draw graphs, plots, images in a window
"""
from tkinter import *

window = Tk()

canvas = Canvas(window, height=500, width=500)
canvas.create_line(0,0,500,500,fill="blue",width=5)
canvas.create_line(500,0,0,500,fill="red",width=5)
canvas.create_rectangle(100,100,400,400,width=5,fill="purple")
canvas.create_polygon(250,100,400,400,100,400,fill="aqua",outline="black")
canvas.create_arc(100,100,400,400, style=PIESLICE, extent=180, start=0, width=5, outline="green", fill="red")
canvas.create_oval(190,190,310,310,fill="white",width=5)
canvas.pack()

window.mainloop()
"""

#keyboard events
"""
from tkinter import *
def doSomething(event):
    print("you pressed: " + event.keysym)
    label.config(text=event.keysym)

window = Tk()

window.bind("<Key>",doSomething)
label = Label(window,font=("Helvetica",100))
label.pack()

window.mainloop()
"""

#mouse events
"""
from tkinter import *
def doSomething(event):
    print("Mouse coordinates: " + str(event.x)+","+str(event.y))

window = Tk()

window.bind("<Button-1>",doSomething) #left mouse click
window.bind("<Button-2>",doSomething) #scroll wheel
window.bind("<Button-3>",doSomething) #right mouse click
window.bind("<ButtonRelease>",doSomething)
window.bind("<Enter>",doSomething) #enter the window
window.bind("<Leave>",doSomething) #leave the window
window.bind("<Motion>",doSomething) #Where the mouse moved

window.mainloop()
"""

#drag & drop
"""
from tkinter import *
def drag_start(event):
    widget = event.widget
    widget.startX = event.x
    widget.startY = event.y
def drag_motion(event):
    widget = event.widget
    x = widget.winfo_x() - widget.startX + event.x
    y = widget.winfo_y() - widget.startY + event.y
    widget.place(x=x,y=y)

window = Tk()
label = Label(window,bg="red",width=10,height=5)
label.place(x=0,y=0)

label2 = Label(window,bg="blue",width=10,height=5)
label2.place(x=100,y=100)


label.bind("<Button-1>",drag_start)
label.bind("<B1-Motion>",drag_motion)

label2.bind("<Button-1>",drag_start)
label2.bind("<B1-Motion>",drag_motion)


window.mainloop()
"""

#move images w/ keys
"""
from tkinter import *

def move_up(event):
    label.place(x=label.winfo_x(), y=label.winfo_y()-10)

def move_down(event):
    label.place(x=label.winfo_x() , y=label.winfo_y() + 10)
def move_right(event):
    label.place(x=label.winfo_x() + 10, y=label.winfo_y())
def move_left(event):
    label.place(x=label.winfo_x() - 10, y=label.winfo_y())

window = Tk()
window.geometry("500x500")

window.bind("<w>",move_up)
window.bind("<s>",move_down)
window.bind("<d>",move_right)
window.bind("<a>",move_left)

window.bind("<Up>",move_up)
window.bind("<Down>",move_down)
window.bind("<Right>",move_right)
window.bind("<Left>",move_left)

myimage = PhotoImage(file='img_1.png', width=100,height=100)
label = Label(window, image=myimage)
label.place(x=0,y=0)

window.mainloop()
"""
#move images on a canvas
"""
from tkinter import *
def move_up(event):
    canvas.move(myimage,0,-10)
def move_down(event):
    canvas.move(myimage,0,10)
def move_right(event):
    canvas.move(myimage,10,0)
def move_left(event):
    canvas.move(myimage,-10,0)


window = Tk()

window.bind("<w>",move_up)
window.bind("<s>",move_down)
window.bind("<d>",move_right)
window.bind("<a>",move_left)

window.bind("<Up>",move_up)
window.bind("<Down>",move_down)
window.bind("<Right>",move_right)
window.bind("<Left>",move_left)

canvas = Canvas(window,width=500,height=500)
canvas.pack()

photoimage = PhotoImage(file='img_1.png',width=150, height=150)
myimage = canvas.create_image(0,0,image=photoimage,anchor=NW)

window.mainloop()
"""

# 2D animations
"""
from tkinter import *
import time

WIDTH = 500
HEIGHT = 500
xVelocity = 3
yVelocity = 2

window = Tk()

canvas = Canvas(window,width=WIDTH,height=HEIGHT)
canvas.pack()

background_photo = PhotoImage(file='img_1.png')
background = canvas.create_image(0,0,image=background_photo,anchor=NW)

photo_image = PhotoImage(file='img_1.png', width=100,height=100)
my_image = canvas.create_image(0,0,image=photo_image,anchor=NW)

image_width = photo_image.width()
image_height = photo_image.height()

while True:
    coordinates = canvas.coords(my_image)
    print(coordinates)
    if(coordinates[0]>=(WIDTH-image_width) or coordinates[0]<0):
        xVelocity = -xVelocity
    if(coordinates[1]>=(HEIGHT-image_height) or coordinates[1]<0):
        yVelocity = -yVelocity
    canvas.move(my_image,xVelocity,yVelocity)
    window.update()
    time.sleep(0.01)

window.mainloop()
"""

#multiple objacts animations
"""
from tkinter import *
import time

class Ball:
    def __init__(self,canvas,x,y,diameter,xVelocity,yVelocity,color):
        self.canvas =canvas
        self.image = canvas.create_oval(x,y,diameter,diameter,fill=color)
        self.xVelocity = xVelocity
        self.yVelocity = yVelocity

    def move(self):
        coordinates = self.canvas.coords(self.image)
        if(coordinates[2]>=(self.canvas.winfo_width()) or coordinates[0]<0):
            self.xVelocity = -self.xVelocity
        if(coordinates[3]>=(self.canvas.winfo_height()) or coordinates[1]<0):
            self.yVelocity = -self.yVelocity

        self.canvas.move(self.image,self.xVelocity,self.yVelocity)

window = Tk()

WIDTH = 500
HEIGHT = 500

canvas = Canvas(window,width=WIDTH,height=HEIGHT)
canvas.pack()

volley_ball = Ball(canvas,0,0,100,1,1,"white")
tennis_ball = Ball(canvas,0,0,50,4,3,"yellow")
basket_ball = Ball(canvas,0,0,125,5,4,"orange")

while True:
    volley_ball.move()
    tennis_ball.move()
    basket_ball.move()
    window.update()
    time.sleep(0.01)

window.mainloop()
"""

#clock program
"""
from tkinter import *
from time import *

def update():
    time_string = strftime("%I:%M:%S %p")
    time_label.config(text=time_string)

    day_string = strftime("%A")
    day_label.config(text=day_string)

    date_string = strftime("%B %d, %Y")
    date_label.config(text=date_string)

    window.after(1000,update)

window = Tk()

time_label = Label(window,font=("Arial",50),fg="#00ff00",bg="black")
time_label.pack()

day_label = Label(window,font=("Ink Free",25))
day_label.pack()

date_label = Label(window,font=("Ink Free",30))
date_label.pack()

update()

window.mainloop()
"""

#send an email
'''
import smtplib

sender = "rakibandrokib@gmail.com"
receiver = "mdrakibulislamandrokib@gmail.com"
password = "Rakib2004"
subject = "Python email test"
body = "I wrote an email! :D"

#header
message = f"""From: Rakib {sender}
To: Rakibul {receiver}
Subject: {subject}\n
{body}
"""
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

server.login(sender,password)
print("logged in...")
server.sendmail(sender,receiver,message)
print("Email has been sent!")
'''

#**********************************
# run .py file with command prompt
#**********************************
# save file as .py (python file)
# go to command prompt
# navigate to directory w/ you file: cd C:\Users\DELL\PycharmProjects\pythonProject
# invoke python interpreter + script: python hello_word.py
"""
print("Hello Word!")
name = input("What's your name?: ")
print("Hello " + name)
"""

#*************
# python pip
#*************
"""
#pip = package manager for packages and modules from python package index
#
#         included for Python version 3.4+
#         open command prompt
#         
#         help:                    pip
#         check:                   pip  --version
#         update:                  pip  install --upgrade pip
#         installed packages:      pip list
#         check outdated packages: pip list --outdated
#         install a package:       pip install "package name"
#**************************************************************************
"""

#py to exe
("(windows defender may prevent from running)"
 "(make sure pip and pyinstaller are installed / updated)"
 ""
 "cd to directory that contains your .py file "
 "pyinstaller "
 "-F               (all in 1 file)"
 "-w               (removes terminal window)  "
 "-i icon.ico      (add custom icon to .exe)"
 "clock_program.py (name of your main python file)"
 ".exe is located in the dist folder")

