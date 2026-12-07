# Python Automation

A collection of practical Python examples covering automation, APIs, files and folders, email, browser automation, web and desktop applications, Google Sheets, image processing, natural language processing, databases, SMS, audio, computer control, word puzzles, and miscellaneous utilities.

**Python files documented: 75**

## Contents

- [00pdf](#00pdf)
- [01apis](#01apis)
- [02_files_and_folders](#02filesandfolders)
- [03emails](#03emails)
- [04stocks](#04stocks)
- [05browser_automation](#05browserautomation)
- [06modern_python_tools](#06modernpythontools)
- [07web_apps_and_desktop_gui_apps](#07webappsanddesktopguiapps)
- [08working_with_google_sheets](#08workingwithgooglesheets)
- [09image_processing](#09imageprocessing)
- [10blur_faces](#10blurfaces)
- [11text_processing](#11textprocessing)
- [12regular_expressions](#12regularexpressions)
- [13natural_language_processing](#13naturallanguageprocessing)
- [14chatbot](#14chatbot)
- [15downloading_uploading_and_sharing](#15downloadinguploadingandsharing)
- [16sql](#16sql)
- [17sms](#17sms)
- [18audio_processing](#18audioprocessing)
- [19controlling_the_computer_audio_mouse_keyboard_and_screenshotting](#19controllingthecomputeraudiomousekeyboardandscreenshotting)
- [20miscellaneous](#20miscellaneous)
- [21taartpuzzle_and_paardesprongpuzzle](#21taartpuzzle_and_paardesprongpuzzle)

## Python files

Every Python file in the repository is listed below. Descriptions are based on the source code in the repository.

### `00pdf/`

| Python file | Description |
|---|---|
| [`00create_pdf.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/00pdf/00create_pdf.py) | Creates a PDF document with FPDF, including sample text and formatting. |
| [`01create_pdf_from_excel.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/00pdf/01create_pdf_from_excel.py) | Reads tabular data with Pandas and writes the data into a PDF document with FPDF. |
| [`02extract_text_from_pdf.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/00pdf/02extract_text_from_pdf.py) | Opens a PDF with PyMuPDF (`fitz`) and extracts and prints text from its pages. |
| [`03extract_tables_from_pdf.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/00pdf/03extract_tables_from_pdf.py) | Uses Tabula to extract tables from PDF documents and work with the resulting tabular data. |

### `01apis/`

| Python file | Description |
|---|---|
| [`00get_news_from_open_news.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/01apis/00get_news_from_open_news.py) | Calls a news API with `requests` and processes the returned news information. |
| [`01weather_forecast_api.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/01apis/01weather_forecast_api.py) | Calls a weather API with `requests` and retrieves forecast information. |
| [`02create_your_own_rest_api.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/01apis/02create_your_own_rest_api.py) | Demonstrates a Flask REST API and retrieving web data with Requests/Beautiful Soup. |
| [`03grammar_correction.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/01apis/03grammar_correction.py) | Sends text to an external grammar-correction service through an HTTP request and displays the result. |

### `02_files_and_folders/`

| Python file | Description |
|---|---|
| [`00add_prefix_to_all_filenames_in_folder.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/02_files_and_folders/00add_prefix_to_all_filenames_in_folder.py) | Adds a configurable prefix to files in a directory using `pathlib`. |
| [`01rename_all_files_based_on_folder.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/02_files_and_folders/01rename_all_files_based_on_folder.py) | Renames files using the name of their containing folder. |
| [`02add_date_created_to_filenames.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/02_files_and_folders/02add_date_created_to_filenames.py) | Reads file creation timestamps and adds the date to filenames. |
| [`03change_file_extensions.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/02_files_and_folders/03change_file_extensions.py) | Changes file extensions in a directory using `pathlib`. |
| [`04create_empty_files_and_delete_forever.py`](https://github.com/fatvdbergdotus/python-automation/blob/main/02_files_and_folders/04create_empty_files_and_delete_forever.py) | Demonstrates creating empty files and permanently deleting files; use with test data only. |
