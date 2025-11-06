from tkinter import *
from tkinter import filedialog

def open_file():
          filepath = filedialog.askopenfilename(title="Open File")
          file = open(filepath,"r")
          print(file.read())
          file.close()

def save_as_file():
          file = filedialog.asksaveasfile(defaultextension=".txt",initialdir="/",title="Save File")
          if file is None:
                    return
          filetext = str(text.get("1.0",END))
          file.write(filetext)
          file.close()

def exit_app():
          window.quit()

def copy_text():
          content_text = text.get("1.0",END)


def cut_text():
          pass

def paste_text():
          pass

window = Tk()

icon = PhotoImage(file="5 people.png")
window.iconphoto(True,icon)

menubar = Menu(window)
window.config(menu=menubar)
window.title("Notepad")
window.geometry("600x400")


file_menu = Menu(menubar,tearoff=0)
menubar.add_cascade(labe="File",menu=file_menu,font=("Arial",9))
file_menu.add_command(label="Open",command=open_file,font=("Arial",9))
file_menu.add_command(label="Save As",command=save_as_file,font=("Arial",9))
file_menu.add_separator()
file_menu.add_command(label="Exit",command=exit_app,font=("Arial",9))

edit_menu = Menu(menubar,tearoff=0)
menubar.add_cascade(labe="Edit",menu=edit_menu,font=("Arial",9))
edit_menu.add_command(label="Copy",command=copy_text,font=("Arial",9))
edit_menu.add_command(label="Paste",command=paste_text,font=("Arial",9))
edit_menu.add_command(label="Cut",command=cut_text,font=("Arial",9))

help_menu = Menu(menubar,tearoff=0)
menubar.add_cascade(labe="Help",menu=help_menu,font=("Arial",9))
help_menu.add_command(label="About",font=("Arial",9))
help_menu.add_command(label="Contact us",font=("Arial",9))

text = Text(window,font=("Arial",12))
text.pack()

window.mainloop()