import tkinter as tk
from tkinter import messagebox
import random

class EmojiGenerator:
    def __init__(self,root):
        self.root=root
        self.root.title('Emoji App')
        self.root.geometry('450x500')
        self.root.configure(bg="#fff9bf")

        self.emoji_data = {
        "Happy": ["😊", "😄", "😃", "😁", "🤩", "😂", "😘"],
        "Sad": ["😢", "😭", "🥺", "😕", "☹️", "😞",'😥'],
        "Angry": ["😡", "🤬", "😤", "👿", "💢",'👺'],
        "Excited": ["😳", "🫣", "🔥", "🥳", "🫪", "🤪",'🤸']}

        self.current_category= None

        self.title_lb=tk.Label(self.root,text="Emoji Generator",font=('Arial',17,'bold'),bg="#fff9bf",fg='#333333')
        self.title_lb.pack(pady=20)

        self.emoji_display=tk.Label(self.root,text='😊',font=('Segoe UI Emoji',60),bg="#fff9bf")
        self.emoji_display.pack(pady=20)

        self.category_lb=tk.Label(self.root,text='Happy',font=('Arial',16,'bold'),bg="#fff9bf",fg='#333333')
        self.category_lb.pack(pady=5)

        self.text_lb=tk.Label(self.root,text='Select Category To Generate Emoji',font=('Arial',15,'bold'),bg='#fff9bf',fg='#333333')
        self.text_lb.pack(pady=10)

        self.btn_frame=tk.Frame(self.root,bg='#fff9bf')
        self.btn_frame.pack(pady=10)

        self.happy_btn=tk.Button(self.btn_frame,text='Happy',font=('Arial',14,'bold'),bg="#2fa3c0",fg='white',command= lambda: self.set_category('Happy'))
        self.happy_btn.grid(row=0,column=0,padx=10,pady=10)

        self.sad_btn=tk.Button(self.btn_frame,text='Sad',font=('Arial',14,'bold'),bg="#2fa3c0",fg='white',command= lambda: self.set_category('Sad'))
        self.sad_btn.grid(row=0,column=1,padx=10,pady=10)

        self.angry_btn=tk.Button(self.btn_frame,text='Angry',font=('Arial',14,'bold'),bg="#2fa3c0",fg='white',command= lambda: self.set_category('Angry'))
        self.angry_btn.grid(row=1,column=0,padx=10,pady=10)

        self.excited_btn=tk.Button(self.btn_frame,text='Excited',font=('Arial',14,'bold'),bg="#2fa3c0",fg='white',command= lambda: self.set_category('Excited'))
        self.excited_btn.grid(row=1,column=1,padx=10,pady=10)

        self.gen_btn=tk.Button(self.root,text='Generate Emoji',font=('Arial',14,'bold'),bg="#136ea3",fg='white',command=self.gen_random)
        self.gen_btn.pack(pady=10)


    def gen_random(self):
        if self.current_category is None:
            messagebox.showwarning('Select Category','Please Select a First Category')
            return

        emoji_list=self.emoji_data[self.current_category]
        selected_emoji=random.choice(emoji_list)
        self.emoji_display.config(text=selected_emoji)


    def set_category(self,category):
        self.current_category=category
        self.category_lb.config(text=category)




if __name__=='__main__':
    window=tk.Tk()
    app=EmojiGenerator(window)
    window.mainloop()
