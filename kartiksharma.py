# Weather Record ADT
class Record:
    def __init__(self, date_value, city_name, temp_celsius):
        self.date = date_value
        self.city = city_name
        self.temperature = temp_celsius

    def __str__(self):
        return f"{self.date} | {self.city} | {self.temperature}°C"


class WeatherSystem:
    def __init__(self, years, cities):
        self.city_to_index = {name: idx for idx, name in enumerate(cities)}
        self.year_to_index = {yr: pos for pos, yr in enumerate(years)}
        num_years = len(years)
        num_cities = len(cities)
        self.grid = [[None] * num_cities for _ in range(num_years)]
        self.city_list = list(cities)
        self.year_list = list(years)

    def add_record(self, year, city, temperature):
        if year in self.year_to_index and city in self.city_to_index:
            self.grid[self.year_to_index[year]][self.city_to_index[city]] = temperature
            print("Inserted", temperature, "for", city, "in", year)

    def remove_record(self, year, city):
        if year in self.year_to_index and city in self.city_to_index:
            self.grid[self.year_to_index[year]][self.city_to_index[city]] = None
            print("Deleted record for", city, "in", year)

    def get_record(self, city, year):
        if year in self.year_to_index and city in self.city_to_index:
            return self.grid[self.year_to_index[year]][self.city_to_index[city]]
        return None

    def show_by_years(self):
        print("Row-Major Access:")
        for i, year in enumerate(self.year_list):
            for j, city in enumerate(self.city_list):
                print(f"{year}, {city}: {self.grid[i][j]}")

    def show_by_cities(self):
        print("Column-Major Access:")
        for j, city in enumerate(self.city_list):
            for i, year in enumerate(self.year_list):
                print(f"{year}, {city}: {self.grid[i][j]}")

    def show_available(self):
        print("Sparse Data Records:")
        for i, year in enumerate(self.year_list):
            for j, city in enumerate(self.city_list):
                if self.grid[i][j] is not None:
                    print(f"{year}, {city}: {self.grid[i][j]}")

    def show_complexity(self):
        info = {
            "add_record": "O(1) time, O(1) space (direct indexing)",
            "remove_record": "O(1) time, O(1) space",
            "get_record": "O(1) time, O(1) space",
            "show_by_years": "O(n*m) time, O(1) space",
            "show_by_cities": "O(n*m) time, O(1) space",
            "storage": f"O(n*m) space where n={len(self.year_list)}, m={len(self.city_list)}"
        }
        return info


def main():
    years_input = input("Enter years (comma-separated, e.g., 2022,2023,2024): ")
    years = [int(y.strip()) for y in years_input.split(",") if y.strip().isdigit()]
    cities_input = input("Enter cities (comma-separated, e.g., Delhi,Mumbai,Chennai): ")
    cities = [c.strip() for c in cities_input.split(",") if c.strip()]
    system = WeatherSystem(years, cities)

    while True:
        print("\nMenu:")
        print("1) Add data")
        print("2) Remove data")
        print("3) Get data")
        print("4) Show data by years")
        print("5) Show data by cities")
        print("6) Show available data")
        print("7) Show complexity info")
        print("8) Exit program")
        user_choice = input("Enter your choice (1-8): ").strip()
        if user_choice == "1":
            try:
                year_val = int(input("Enter year: "))
                city_val = input("Enter city: ").strip()
                temp_val = float(input("Enter temperature: "))
                system.add_record(year_val, city_val, temp_val)
            except Exception as e:
                print("Invalid input:", e)
        elif user_choice == "2":
            try:
                year_val = int(input("Enter year: "))
                city_val = input("Enter city: ").strip()
                system.remove_record(year_val, city_val)
            except Exception as e:
                print("Invalid input:", e)
        elif user_choice == "3":
            try:
                year_val = int(input("Enter year: "))
                city_val = input("Enter city: ").strip()
                result = system.get_record(city_val, year_val)
                if result is not None:
                    print(f"Temperature for {city_val} in {year_val}: {result}")
                else:
                    print("No record found.")
            except Exception as e:
                print("Invalid input:", e)
        elif user_choice == "4":
            print("\n--- Row Major ---")
            system.show_by_years()
        elif user_choice == "5":
            print("\n--- Column Major ---")
            system.show_by_cities()
        elif user_choice == "6":
            print("\n--- Sparse Data ---")
            system.show_available()
        elif user_choice == "7":
            print("\n--- Complexity Analysis ---")
            for k, v in system.show_complexity().items():
                print(k, ":", v)
        elif user_choice == "8":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()