from logic.school_manager import SchoolManager
from ui.menu import SchoolMenu
from data.storage import JSONStorage
from data.seed_data import seed_database


def main():
    manager = SchoolManager()
    storage = JSONStorage("school_data.json")

    storage.load(manager)

    if not manager.get_all_students():
        seed_database(manager)
        storage.save(manager)

    menu = SchoolMenu(manager)
    try:
        menu.run()
    finally:
        storage.save(manager)


if __name__ == "__main__":
    main()