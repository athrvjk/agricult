import datetime

# In-memory data storage. For a real application, use a database (e.g., SQLite, PostgreSQL) or file storage.
farm_data = {
    "crops": [],
    "tasks": [],
    "inventory": {}
}

def display_menu():
    """Displays the main menu to the user."""
    print("\n--- AgriApp Main Menu ---")
    print("1. Crop Management")
    print("2. Task Manager")
    print("3. Inventory Management")
    print("4. Weather Forecast (Placeholder)")
    print("5. Exit")

def crop_management():
    """Handles crop-related operations."""
    while True:
        print("\n--- Crop Management ---")
        print("1. Add New Crop")
        print("2. View All Crops")
        print("3. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter crop name: ")
            planting_date_str = input("Enter planting date (YYYY-MM-DD): ")
            try:
                planting_date = datetime.datetime.strptime(planting_date_str, "%Y-%m-%d").date()
                days_to_harvest = int(input("Enter estimated days to harvest: "))
                harvest_date = planting_date + datetime.timedelta(days=days_to_harvest)
                
                crop = {
                    "name": name,
                    "planting_date": planting_date,
                    "estimated_harvest_date": harvest_date
                }
                farm_data["crops"].append(crop)
                print(f"'{name}' added successfully.")
            except (ValueError, TypeError):
                print("Invalid date format or number. Please try again.")

        elif choice == '2':
            if not farm_data["crops"]:
                print("No crops found.")
            else:
                print("\n--- List of Crops ---")
                for idx, crop in enumerate(farm_data["crops"]):
                    print(f"{idx + 1}. Name: {crop['name']}, Planted: {crop['planting_date']}, Est. Harvest: {crop['estimated_harvest_date']}")
        
        elif choice == '3':
            break
        else:
            print("Invalid choice. Please try again.")

def task_manager():
    """Handles farm tasks."""
    while True:
        print("\n--- Task Manager ---")
        print("1. Add New Task")
        print("2. View Tasks")
        print("3. Mark Task as Complete")
        print("4. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            task_description = input("Enter task description: ")
            farm_data["tasks"].append({"description": task_description, "completed": False})
            print("Task added.")
        
        elif choice == '2':
            if not farm_data["tasks"]:
                print("No tasks found.")
            else:
                print("\n--- To-Do List ---")
                for idx, task in enumerate(farm_data["tasks"]):
                    status = "Done" if task["completed"] else "Pending"
                    print(f"{idx + 1}. {task['description']} [{status}]")

        elif choice == '3':
            if not farm_data["tasks"]:
                print("No tasks to mark.")
                continue
            try:
                task_num = int(input("Enter task number to mark as complete: "))
                if 1 <= task_num <= len(farm_data["tasks"]):
                    farm_data["tasks"][task_num - 1]["completed"] = True
                    print("Task marked as complete.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '4':
            break
        else:
            print("Invalid choice.")

def inventory_management():
    """Manages farm inventory like seeds, fertilizers, etc."""
    while True:
        print("\n--- Inventory Management ---")
        print("1. Add/Update Item")
        print("2. View Inventory")
        print("3. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            item_name = input("Enter item name (e.g., Fertilizer): ").lower()
            try:
                quantity = float(input("Enter quantity: "))
                unit = input("Enter unit (e.g., kg, L, bags): ")
                farm_data["inventory"][item_name] = {"quantity": quantity, "unit": unit}
                print(f"Inventory updated for '{item_name}'.")
            except ValueError:
                print("Invalid quantity. Please enter a number.")

        elif choice == '2':
            if not farm_data["inventory"]:
                print("Inventory is empty.")
            else:
                print("\n--- Farm Inventory ---")
                for item, details in farm_data["inventory"].items():
                    print(f"- {item.capitalize()}: {details['quantity']} {details['unit']}")
        
        elif choice == '3':
            break
        else:
            print("Invalid choice.")

def get_weather_forecast():
    """Placeholder for a weather forecast feature."""
    print("\n--- Weather Forecast ---")
    print("This feature is not yet implemented.")
    print("To implement, you can use a weather API like OpenWeatherMap.")
    print("Example: Get 5-day forecast for your farm's location.")

def main():
    """Main function to run the application."""
    print("Welcome to AgriApp - Your Farming Assistant!")
    
    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            crop_management()
        elif choice == '2':
            task_manager()
        elif choice == '3':
            inventory_management()
        elif choice == '4':
            get_weather_forecast()
        elif choice == '5':
            print("Exiting AgriApp. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()