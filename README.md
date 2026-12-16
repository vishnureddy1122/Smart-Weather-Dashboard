# Smart Weather Dashboard

## Project Overview

Smart Weather Dashboard is a Python-based desktop application that provides current weather information and a seven-day weather forecast for different cities. The application uses the Open-Meteo API to retrieve weather data and displays it through a graphical user interface.

The main purpose of this project is to make weather information easily accessible without requiring users to visit multiple websites. Users can search for cities, view temperature trends, save their favourite locations and export forecast data for future reference.

## Project Objectives

- Develop a functional and user-friendly Python application.
- Retrieve weather information using an external API.
- Apply object-oriented programming concepts.
- Display weather forecasts using graphical visualizations.
- Store favourite cities using JSON file handling.
- Handle invalid inputs, network failures and file-related errors.

## Application Features

- Search for cities by name.
- Display current temperature and weather conditions.
- View humidity, wind speed and feels-like temperature.
- Display a seven-day weather forecast.
- Visualize minimum and maximum temperature trends.
- Save and remove favourite cities.
- Export weather forecast information into a CSV file.
- Display appropriate error messages for invalid inputs and connection failures.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Tkinter | Graphical user interface |
| Open-Meteo API | Weather and geographical data |
| Requests | API communication |
| Matplotlib | Temperature visualization |
| JSON | Storing favourite cities |
| CSV | Exporting forecast information |
| Unittest | Automated testing |
| Git and GitHub | Version control |
| Visual Studio Code | Development environment |

## Project Structure

```text
Smart-Weather-Dashboard/
│
├── main.py
├── weather_api.py
├── weather_dashboard.py
├── file_manager.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── favourites.json
│
└── tests/
    └── test_weather.py
```

## File Description

- **main.py:** The starting point of the application. It initializes and launches the weather dashboard.
- **weather_api.py:** Handles communication with the Open-Meteo API and retrieves weather information.
- **weather_dashboard.py:** Manages the graphical interface, user interactions, weather information and temperature charts.
- **file_manager.py:** Handles saving, reading and removing favourite cities and exporting forecast data.
- **requirements.txt:** Contains the external Python libraries required to run the application.
- **favourites.json:** Stores the user's favourite cities.
- **test_weather.py:** Contains automated tests for important application functions.
- **.gitignore:** Prevents unnecessary local files from being included in the Git repository.


## Installation and Execution

Download or clone the GitHub repository. Open the project folder in Visual Studio Code and select Terminal → New Terminal.

### macOS

**Step 1: Check the Python version**

```bash
python3 --version
```

**Step 2: Install Tkinter if it is missing**

For Homebrew users running Python 3.14:

```bash
brew install python-tk@3.14
```

Use the Tkinter package that matches the installed Python version.

**Step 3: Create a virtual environment**

```bash
python3 -m venv .venv
```

**Step 4: Activate the virtual environment**

```bash
source .venv/bin/activate
```

**Step 5: Install the required libraries**

```bash
python -m pip install -r requirements.txt
```

**Step 6: Verify Tkinter**

```bash
python -m tkinter
```

Close the demonstration window after verifying that Tkinter is working.

**Step 7: Run the application**

```bash
python main.py
```

### Windows

Open the terminal using PowerShell and execute the following commands:

```powershell
py --version
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m tkinter
```

Close the Tkinter demonstration window and execute:

```powershell
python main.py
```

If Tkinter is unavailable, install Python with Tcl/Tk support from the official Python website.

### Linux

For Ubuntu or Debian, install Tkinter if required:

```bash
sudo apt install python3-tk python3-venv
```

Execute the following commands:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m tkinter
```

Close the demonstration window and run:

```bash
python main.py
```

## How to Use the Application

1. Launch the application using the execution command.
2. Enter a city name in the search field.
3. Click the Search button to retrieve weather information.
4. View the current weather conditions and seven-day forecast.
5. Observe the minimum and maximum temperature trends in the graph.
6. Click Save favourite to store the selected city.
7. Use the dropdown menu to access previously saved cities.
8. Click Remove to delete a favourite city.
9. Click Export CSV to save the forecast information.

## Application Design

The application follows an object-oriented approach. Different responsibilities are divided into separate classes and Python files.

The API component is responsible for retrieving weather information, while the graphical interface manages user interaction and visualization. The file management component handles local data storage and CSV exports.

Separating these responsibilities makes the application easier to understand, maintain, test and improve.

## API Integration

The application uses two services provided by Open-Meteo.

### Geocoding API

The Geocoding API converts a city name into geographical coordinates, including latitude and longitude.

### Weather Forecast API

The Weather Forecast API uses these coordinates to retrieve current weather conditions and seven-day forecast information.

The API responses are received in JSON format and processed before being displayed on the dashboard.

The public non-commercial Open-Meteo API does not require an API key.

## File Handling

The application uses JSON to store favourite cities locally. Saved cities remain available when the application is closed and reopened.

CSV file handling allows users to export forecast information, which can be opened using spreadsheet applications such as Microsoft Excel.

## Exception Handling

Exception handling is used to manage unexpected situations during application execution.

The application handles situations such as:

- Empty city names.
- Invalid or unavailable city names.
- Internet connection failures.
- Unsuccessful API requests.
- Invalid JSON data.
- File reading and writing errors.

Appropriate error messages help users understand problems without unnecessarily terminating the application.

## Testing

Automated testing is implemented using Python's built-in unittest module.

To execute the tests, run:

```bash
python -m unittest discover -s tests -v
```

The automated tests cover:

- Empty city input.
- City not found.
- Simulated API responses.
- Saving and reading favourite cities.
- Invalid JSON files.
- CSV export functionality.

Manual testing was also performed by searching different cities, checking forecast visualizations, managing favourite cities and exporting weather information.

## Challenges and Limitations

One of the challenges during application setup was the availability of Tkinter in the Python environment. This was resolved on macOS by installing the appropriate Tkinter package through Homebrew.

The application requires an internet connection to retrieve weather information. If the external API becomes unavailable, weather searches cannot be completed.

Another limitation is that cities with identical names may return the first matching location from the geocoding service.

Weather forecasts are estimates and may change depending on atmospheric conditions and updates from the weather provider.

## Future Improvements

The application could be improved by adding:

- Hourly weather forecasts.
- Weather alerts and notifications.
- Automatic location detection.
- Celsius and Fahrenheit temperature options.
- Multiple city selection for similar city names.
- Offline access to previously retrieved weather information.
- Additional weather visualizations.

## Conclusion

The Smart Weather Dashboard demonstrates the practical use of Python programming to solve a real-world problem. It combines API integration, object-oriented programming, graphical interfaces, file handling, exception handling and data visualization in a single application.

The project provides a straightforward way to access weather information while demonstrating how different Python concepts can work together to build a functional desktop application.

## References

- Open-Meteo Weather API: https://open-meteo.com/en/docs
- Open-Meteo Geocoding API: https://open-meteo.com/en/docs/geocoding-api
- Python Documentation: https://docs.python.org/3/
- Tkinter Documentation: https://docs.python.org/3/library/tkinter.html
- Matplotlib Documentation: https://matplotlib.org/stable/
- Requests Documentation: https://requests.readthedocs.io/

## Author

**Padigapati Vishnu Vardhan Reddy**

Computer Science and Engineering graduate with an interest in Python development, software engineering, API integration and software testing.

This project was developed to gain hands-on experience in Python application development, object-oriented programming, API integration, data visualization and automated testing.