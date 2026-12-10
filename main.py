from gui.main_window import MainWindow
from database.database import create_table

if __name__ == "__main__":

    create_table()
    app = MainWindow()
    app.mainloop()
