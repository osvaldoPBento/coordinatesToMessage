import io
from bs4 import BeautifulSoup
import pypdf
import requests
#from dat_treater import load_file

def main():
  content = get_url()
  save_on_file(content)
  #choice = input(
  #    "Options:\n 1. Save text to file.\n 2. Print on Prompt.\n 3. Both.\n 4. Load SAVED File.\n ... : "
  #).strip()

  #if choice in {"4"}:
  loaded_coordinates = load_file("temp_content.txt")
  reordered = reorder(loaded_coordinates)
  sorted_cords = sorter(reordered)

  # Get the letter's size
  y_cor = sorted_cords[-1][0] # Letter High
  x_cor = sorted_cords[-1][1] # Lenght Printable

  filled_list = my_list_filler(sorted_cords, x_cor)
  reversa = reverser(filled_list)
  transposed_list = driver(reversa)
  paper = line_maker(transposed_list)
  my_printer(paper)

  return True
  
  #if choice not in {"1", "2", "3"}:
  #  print("Invalid option. Please choose 1, 2, or 3.")
  #  return

  #content = get_url()
  #if content is None:
  #  return

  #if choice in {"2", "3"}:
  #  print(content)
  #if choice in {"1", "3"}:
  #  save_on_file(content)

def get_url():
    source = input("Enter the URL (PDF or Google Doc): ").strip()

    try:
        response = requests.get(source, timeout=15)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "").lower()

        # Case 1: The URL points to an actual PDF
        #if "application/pdf" in content_type or response.content.startswith(
        #    b"%PDF"
        #):
        #  pdf_file = io.BytesIO(response.content)
        #  reader = pypdf.PdfReader(pdf_file)
        #  pages_text = []
        #  for page_num, page in enumerate(reader.pages, start=1):
        #    pages_text.append(
        #        f"--- Page {page_num} ---\n{page.extract_text() or ''}"
        #    )
        #  print(f"\nSuccessfully loaded PDF ({len(reader.pages)} pages).\n")
        #  return "\n\n".join(pages_text)

        # Case 2: The URL points to an HTML webpage (like Google Docs /pub)
        #elif "text/html" in content_type or response.content.lstrip().startswith(
        if "text/html" in content_type or response.content.lstrip().startswith(
            #    b"<"
            ):
            campbells = BeautifulSoup(response.text, "html.parser")
            # Extract clean text separated by newlines
            loaded_text = campbells.get_text(separator="\n", strip=True)
            print("\nSuccessfully loaded Webpage (HTML).\n")
            return loaded_text

        else:
            #print(f"Error: Unsupported content type ({content_type}).")
            print(f"Error: Unsupported content type ({content_type}).")
            return None

    except requests.exceptions.MissingSchema:
        print("Error: Invalid URL. Make sure it starts with http:// or https://")
    except requests.exceptions.RequestException as e:
        print(f"Network or HTTP error: {e}")
    #except pypdf.errors.PdfReadError:
    #print("Error: Could not read the PDF file.")

    return content_type

def save_on_file(text_content):
  #file_name = input("Enter a file name (e.g., output.txt): ").strip()
  file_name = "temp_content.txt"
  try:
    with open(file_name, "w", encoding="utf-8") as file:
      file.write(text_content)
    #print("SAVED!")
  except Exception as e:
    print(f"[ERROR] Could not save file: {e}")

  return True

def load_file(source):
    coordinates = []
    i = -1

    try:
        with open(source, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file]
        for line in lines:
            if i > 0:
                coordinates.append(line)
            if line.startswith('y-'):
                i = i + 2
    except FileNotFoundError:
        return False

    #reorder(coordinates)
    return coordinates

def reorder (source):
    org_cords = []
    cord = 3

    # Slices a list into lists of size 3
    cords = [source[i : i + cord] for i in range(0, len(source), cord)]

    # Organizes [X, Char,Y] into [Y,X,Char]
    for cord in cords:
        org_cord = []
        org_cord.append(int(cord[2]))
        org_cord.append(int(cord[0]))
        org_cord.append(cord[1].strip())
        #print(org_cords)
        org_cords.append(org_cord)

    #sorter(org_cords)
    return org_cords

def sorter(source):
    sorted_cords = sorted(source)

    return sorted_cords

def my_list_filler(list, n_lines):
  # Store existing coordinates in a lookup dictionary: {(y, x): char}
  blocks = {(y, x): block for y, x, block in list}
  filled_list = []

  # Loop through every row (y = i) and every column (x = j)
  for y in range(n_lines):
    for x in range(n_lines + 1):
      # Get the character if (i, j) exists, otherwise default to a space " "
      block = blocks.get((y, x), "#")
      filled_list.append([y, x, block])

  return filled_list

def reverser(lista):
    lista_reversa = list(reversed(lista))
    return lista_reversa

def driver(list):
    print_read =[]
    print_read = sorted(list, key=lambda x: (-x[0], x[1]))
    return print_read

def line_maker(my_list):
    lines = {}

    for sublist in my_list:
        line = sublist[0]
        block = sublist[2]

        if line not in lines:
            #print(f"creating: {line}")
            lines[line] = []

        lines[line].append(block)

    return lines

def my_printer(my_dict):
    print("On:")
    for lines in my_dict:
        print("".join(my_dict[lines]))

    return True

if __name__ == "__main__":
  main()
