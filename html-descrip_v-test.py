import io
from bs4 import BeautifulSoup
import requests
import atexit
import os
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python g-docs-dec.py <url>")
        sys.exit(1)

    doc_url = sys.argv[1]

    try:
        content = get_url(doc_url)
        save_on_file(content)
        loaded_coordinates = load_file("temp_content.txt")
        reordered = reorder(loaded_coordinates)
        sorted_cords = sorter(reordered)
        x_cor = sorted_cords[-1][1]
        filled_list = my_list_filler(sorted_cords, x_cor)
        reversa = reverser(filled_list)
        transposed_list = driver(reversa)
        paper = line_maker(transposed_list)
        my_printer(paper)

        return True
    except Exception as e:
        print()

def get_url(source):
    try:
        response = requests.get(source, timeout=15)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "").lower()

        if "text/html" in content_type or response.content.lstrip().startswith(b"<"):
            campbells = BeautifulSoup(response.text, "html.parser")
            loaded_text = campbells.get_text(separator="\n", strip=True)
            print("\nSuccessfully loaded Webpage (HTML).\n")
            return loaded_text
        else:
            print(f"Error: Unsupported content type ({content_type}).")
            return None

    except requests.exceptions.MissingSchema:
        print("Error: Invalid URL. Make sure it starts with http:// or https://")
    except requests.exceptions.RequestException as e:
        print(f"Network or HTTP error: {e}")

    return True

def save_on_file(text_content):
  file_name = "temp_content.txt"
  try:
    with open(file_name, "w", encoding="utf-8") as file:
      file.write(text_content)

    atexit.register(
        lambda: os.remove(file_name) if os.path.exists(file_name) else None
    )
    return True
  except Exception as e:
    print(f"[ERROR] Could not save file: {e}")
    return False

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

    cords = [source[i : i + cord] for i in range(0, len(source), cord)]

    for cord in cords:
        org_cord = []
        org_cord.append(int(cord[2]))
        org_cord.append(int(cord[0]))
        org_cord.append(cord[1].strip())
        org_cords.append(org_cord)

    return org_cords

def sorter(source):
    sorted_cords = sorted(source)

    return sorted_cords

def my_list_filler(list, n_lines):
  blocks = {(y, x): block for y, x, block in list}
  filled_list = []

  for y in range(n_lines):
    for x in range(n_lines + 1):
      block = blocks.get((y, x), " ")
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
            lines[line] = []

        lines[line].append(block)

    return lines

def my_printer(my_dict):
    for lines in my_dict:
        print("".join(my_dict[lines]))
    return True

if __name__ == "__main__":
  main()
