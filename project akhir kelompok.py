import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image
from PIL import ImageTk
import pymysql

connection=pymysql.connect(host='localhost',
user='root',
password='',
database='dbkepegawaian',
)
#==========================================================================================================
def halamanAdmin():
    def tampilkanData():
        for data in trv.get_children():
            trv.delete(data)
        for array in bacaData():
            trv.insert(parent='', index='end', iid=array, text="", values=array)
        trv.grid(row=3, column=1, columnspan=5, padx=20, pady=20)
    
    def bacaData():
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM manajemen_pegawai")
        results = cursor.fetchall() #Mengambil semua hasil query dalam bentuk list.
        connection.commit()#Mengonfirmasi bahwa query dijalankan 
        return results

    def tambahData():
        namapegawai = str(entr1.get())
        email = str(entr2.get())
        alamat = str(entr3.get(1.0, 'end-1c'))
        provinsi= str(entr4.get())
        status = str(statusvariable.get())
        
        if (namapegawai == "" or email == "" or alamat == "" or provinsi == "" or status == ""):
            messagebox.showinfo("Maaf", "Silakan isi semua data!")
            return
        else :
            try:
                cursor = connection.cursor()
                sql = "INSERT INTO manajemen_pegawai (Nama_Pegawai, Email, Alamat,Provinsi, Status) VALUES (%s, %s, %s, %s,%s)"
                cursor.execute(sql, (namapegawai, email, alamat, provinsi, status))
                connection.commit()
                messagebox.showinfo("Tambah Data", "Data berhasil ditambahkan!")
            except Exception as e:
                messagebox.showinfo("Maaf", f"Ada error: {e}")
                return

        messagebox.showinfo("Berhasil", "DATA SUDAH DITAMBAH")
        
        clear_fields()
        tampilkanData()
        tampilkanData()
    def hapusData():
        messagebox.showinfo(title="Hapus Data", message="Are you sure?")
        pilihData = trv.selection()[0]
        namapegawai = str(trv.item(pilihData)['values'][0]) #Mengambil item yang dipilih di Treeview.
        print(namapegawai)
            
        try:
            cursor = connection.cursor()
            sql = "DELETE FROM manajemen_pegawai WHERE Nama_Pegawai = %s"
            cursor.execute(sql, (namapegawai,))
            connection.commit()
        except Exception as e:
            messagebox.showinfo("Maaf", f"Ada error: {e}")
            return

        messagebox.showinfo(title="Berhasil", message="Data berhasil dihapus")
        clear_fields()
        tampilkanData()


    def clear_fields():
        entr1.delete(0, 'end')
        entr2.delete(0, 'end')
        entr3.delete(1.0, 'end-1c')
        entr4.delete(0, 'end')
    def updateData():
        pilihData = trv.selection()[0]
        namapegawai = str(entr1.get())
        email = str(entr2.get())
        alamat = str(entr3.get(1.0, 'end-1c'))
        provinsi= str(entr4.get())
        status = str(statusvariable.get())
        print (status)

        
        if not (namapegawai and email and alamat and provinsi and status):
            messagebox.showinfo("Maaf", "Silakan isi semua data!")
            return

        cursor = connection.cursor()
        sql = """UPDATE manajemen_pegawai SET Email = %s, Alamat = %s , Provinsi = %s, Status = %s WHERE Nama_Pegawai = %s"""
        cursor.execute(sql, (email, alamat, provinsi,status,namapegawai))
        connection.commit()
        messagebox.showinfo("Update Data", "Data berhasil diupdate!")
        trv.delete(pilihData)
        trv.insert('', 'end', values=(namapegawai, email, alamat,provinsi, status))
        clear_fields()
    
        tampilkanData()

        tampilkanData()
    layar1=tk.Tk()
    w=900
    h=700
    ws=layar1.winfo_screenwidth()
    hs=layar1.winfo_screenheight()
    x = (ws/2) - (w/2) #agar ditengah2
    y = (hs/2) - (h/2)
    layar1.geometry('%dx%d+%d+%d' %(w,h,x,y))
    layar1.resizable(False, False)#untuk lebar
    layar1.withdraw
    layar1.title("halaman admin")
    
    namapegawaivariable=tk.StringVar()
    emailvariable=tk.StringVar()
    alamatvariable=tk.StringVar()
    provinsi=tk.StringVar()
    statusvariable=tk.StringVar()
    entry5=tk.StringVar()
    

    def selectItem(a):
        curItem = trv.focus()
        namapegawai = trv.item(curItem)['values'][0]
        namapegawaivariable.set(namapegawai)
        entr1.configure(textvariable=namapegawaivariable)
        
        email = trv.item(curItem)['values'][1]
        emailvariable.set(email)
        entr2.configure(textvariable=emailvariable)
        
        alamat = trv.item(curItem)['values'][2]
        entr3.delete('1.0', "end-1c")
        entr3.insert("1.0", alamat)

        provinsi_value = trv.item(curItem)['values'][3]  # Ambil nilai provinsi
        provinsi.set(provinsi_value)  # Set nilai provinsi ke StringVar
        entr4.configure(textvariable=provinsi)
        
        status = trv.item(curItem)['values'][4]
        statusvariable.set(status)
    
  # Frame 1: Logo dan Header
    frame1 = tk.Frame(layar1, padx=0, pady=0, borderwidth=2, bg="#A7D8D0")
    frame1.pack(fill='y', expand=True)

    try:
        img = Image.open("LOGO SEKOLAH.png")
        img = img.resize((150, 150))
        img_tk = ImageTk.PhotoImage(img)
        lbl_img = tk.Label(frame1, image=img_tk, bg="#A7D8D0", )
        lbl_img.grid(row=0, column=0, padx=10, pady=5)
    except Exception as e:
        print(f"Gambar tidak ditemukan: {e}")
        
    lbl1 = tk.Label(frame1, text="MANAJEMEN PEGAWAI\nSEKOLAH PADANG DASAR PADANG SELATAN", 
                    font=("Arial", 23, "bold"), bg="#A7D8D0", justify="center", anchor="center")
    lbl1.grid(row=0, column=1, sticky='ew', padx=10)

    # Frame 2: Form Input
    frame2 = tk.Frame(layar1, padx=10, pady=10, borderwidth=2,bg="#A7D8D0")
    frame2.pack(fill='x', expand=False)

    lbl2 =tk.Label(frame2, text="Nama Pegawai")
    lbl2.grid(row=0, column=0, sticky='w', padx=5, pady=5)
    lbl3 = tk.Label(frame2, text='Email')
    lbl3.grid(row=1, column=0,sticky='w', padx=5, pady=5)
    txt3 = tk.Label(frame2, text='Alamat')
    txt3.grid(row=2, column=0, columnspan=2, sticky='w',padx=5, pady=5)
    lbl4 = tk.Label(frame2, text='Provinsi')
    lbl4.grid(row=3, column=0, columnspan=2, sticky='w',padx=5, pady=5)
    lbl5 = tk.Label(frame2, text='Status')
    lbl5.grid(row=4, column=0, columnspan=2, sticky='w',padx=5, pady=5)


    entr1 = tk.Entry(frame2, textvariable=namapegawaivariable, width=50)
    entr1.grid(row=0, column=1, padx=5, pady=5)
    entr2 = tk.Entry(frame2, width=50, textvariable=emailvariable)
    entr2.grid(row=1, column=1, sticky='w', padx=5, pady=5)
    entr3 = tk.Text(frame2, height=3, width=30)
    entr3.grid(row=2, column=1, sticky='w', padx=5, pady=5)
    entr4 = ttk.Combobox(frame2, textvariable=provinsi, values=["Aceh", "Sumatera Utara", "Sumatera Barat", "Sumatera Selatan", "Jambi", "Riau"], width=38)
    entr4.grid(row=3, column=1, sticky='w', padx=5, pady=5)
    
    # Radio Buttons for Status
    choices = ["Pegawai Tetap", "Pegawai Kontrak"]
    for i, choice in enumerate(choices):
        tk.Radiobutton(frame2, text=choice, variable=statusvariable, value=choice).grid(row=4, column=i+1, sticky='w')

   
    btn1 = tk.Button(frame2, text="TAMBAH", command=tambahData)
    btn1.grid(row=6, column=0, pady=5)
    btn2 = tk.Button(frame2, text="UPDATE", command=updateData)
    btn2.grid(row=6, column=1, pady=5)
    btn3 = tk.Button(frame2, text="HAPUS", command=hapusData)
    btn3.grid(row=6, column=2, pady=5)

    # Frame 3: Tabel untuk Menampilkan Data dari Database
    frame3 = tk.Frame(layar1, padx=10, pady=10, borderwidth=2, bg="#A7D8D0")
    frame3.pack(fill='both', expand=True)
    trv = ttk.Treeview(frame3)
    trv["columns"] = ("Nama Pegawai", "Email","Alamat" ,"Provinsi","Status") # buat kolom
    trv['show'] = 'headings'
    # Membuat Treeview untuk menampilkan data
    trv.column("Nama Pegawai", width=200, anchor='w')
    trv.column("Email", width=200, anchor='center')
    trv.column("Alamat", width=150, anchor='w')
    trv.column("Provinsi", width=150, anchor='w')
    trv.column("Status", width=150, anchor='center')

    # Menambahkan header ke Treeview
    trv.heading("Nama Pegawai", text="Nama Pegawai")
    trv.heading("Email", text="Email")
    trv.heading("Alamat", text="Alamat")
    trv.heading("Provinsi", text="Provinsi")
    trv.heading("Status", text="Status")
    trv.bind('<ButtonRelease-1>', selectItem)
   
    tampilkanData()

    layar1.mainloop()
#================================================================================================================================================
def halamanProfile():
    layar1=tk.Tk()
    w=400
    h=400
    ws=layar1.winfo_screenwidth()
    hs=layar1.winfo_screenheight()
    x = (ws/2) - (w/2) #agar ditengah2
    y = (hs/2) - (h/2)
    layar1.geometry('%dx%d+%d+%d' %(w,h,x,y))
    layar1.resizable(False, False)#untuk lebar supaya tidak trgeser-geser
    layar1.title("halaman profile")
    
    frame = tk.Frame(layar1, relief="ridge", borderwidth=2, padx=10, pady=10,bg="#A7D8D0")
    frame.pack(fill="both", expand=True, padx=10, pady=10)
    
    try:
        img = Image.open("LOGO SEKOLAH.png")
        img = img.resize((100, 100))
        img_tk = ImageTk.PhotoImage(img)
        lbl_img = tk.Label(frame, image=img_tk ,bg="#A7D8D0")
        lbl_img.grid(row=0, column=0,columnspan=2, pady=20)
    except Exception as e:
        print(f"Gambar tidak ditemukan: {e}")
        # Menampilkan data pengguna dengan grid, diatur agar rata tengah
    tk.Label(frame, text="Nama     :", font=("Helvetica", 12),bg="light grey").grid(row=1, column=0, sticky="w", padx=10, pady=10)
    tk.Label(frame, text="Budi Rahmat" , font=("Helvetica", 12),bg="light grey").grid(row=1, column=1, sticky="w", padx=10)

    tk.Label(frame, text="Email     :", font=("Helvetica", 12),bg="light grey").grid(row=2, column=0, sticky="w", padx=10, pady=10)
    tk.Label(frame, text="budi@gmail.com", font=("Helvetica", 12),bg="light grey").grid(row=2, column=1, sticky="w", padx=10)

    tk.Label(frame, text="Alamat   :", font=("Helvetica", 12),bg="light grey").grid(row=3, column=0, sticky="w", padx=10, pady=10)
    tk.Label(frame, text="Jl Bypass Raya Kota Padang" , font=("Helvetica", 12),bg="light grey").grid(row=3, column=1, sticky="w", padx=10)

    tk.Label(frame, text="Provinsi :", font=("Helvetica", 12),bg="light grey").grid(row=4, column=0, sticky="w", padx=10, pady=10)
    tk.Label(frame, text="Sumatera Barat", font=("Helvetica", 12),bg="light grey").grid(row=4, column=1, sticky="w", padx=10)

    # Menjalankan loop GUI
    layar1.mainloop()

#halaman login===========================================================================
    
layar1=tk.Tk()
layar1.title('sistem kepegawaian')

w=200
h=200
ws=layar1.winfo_screenwidth()
hs=layar1.winfo_screenheight()
x = (ws/2) - (w/2) #agar ditengah2
y = (hs/2) - (h/2)
layar1.geometry('%dx%d+%d+%d' %(w,h,x,y))
layar1.resizable(False, False)#untuk lebar


#FRAME 1a
frame1=tk.Frame(layar1, padx=5, pady=5, borderwidth=2,background='#A7C7E7')
frame1.pack(fill='y', expand=True)

try:
    img = Image.open("LOGO SEKOLAH.png")
    img = img.resize((120, 100))
    img_tk = ImageTk.PhotoImage(img)
    
    lbl_img = tk.Label(frame1, image=img_tk, bg="#A7C7E7")
    lbl_img.grid(row=0, column=2, padx=5, pady=5)
except Exception as e:
    print(f"Gambar tidak ditemukan: {e}")


def login():
    email=(entr1.get())
    password=(entr2.get())
    if(email=="admin@gmail.com"and password=="123"):
        messagebox.showinfo("Login Berhasil", "Selamat datang di halaman Admin")
        layar1.destroy()
        halamanAdmin()
    elif(email=="user@gmail.com"and password=="456"):
        messagebox.showinfo("Login Berhasil", "Selamat datang di halaman profil")
        layar1.destroy()
        halamanProfile() 
    else:
        messagebox.showinfo("error","email atau password salah")
        return
lbl1=tk.Label(frame1,text="Email",bg="#A7C7E7")
lbl1.grid(row=5,column=0,sticky='w' )
lbl2=tk.Label(frame1,text='Pasword',bg="#A7C7E7")
lbl2.grid(row=6,column=0,sticky='w' )
entr1=tk.Entry(frame1,width=20,bg="#A7D8D0")
entr1.grid(row=5,column=2,columnspan=20,sticky='w', padx=0)
entr2=tk.Entry(frame1,width=20,bg="#A7D8D0")
entr2.grid(row=6,column=2, columnspan=20, sticky='w', padx=0)
btn1=tk.Button (frame1, text="Login", font=('Arial',12),command=login,bg="light blue")
btn1.grid(row=7, column=2,columnspan=1, pady=5)
layar1.mainloop()

