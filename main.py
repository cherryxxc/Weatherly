from database.database import create_table
from gui.main_window import MainWindow

if __name__ == "__main__":

    create_table()
    app = MainWindow()
    app.mainloop()
