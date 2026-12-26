import io
from bs4 import BeautifulSoup
import pypdf
import requests
from dat_treater import load_file


def fetch_content_from_url():
  url = input("Enter the URL (PDF or Google Doc): ").strip()

  try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    content_type = response.headers.get("Content-Type", "").lower()

    # Case 1: The URL points to an actual PDF
    if "application/pdf" in content_type or response.content.startswith(
        b"%PDF"
    ):
      pdf_file = io.BytesIO(response.content)
      reader = pypdf.PdfReader(pdf_file)
      pages_text = []
      for page_num, page in enumerate(reader.pages, start=1):
        pages_text.append(
            f"--- Page {page_num} ---\n{page.extract_text() or ''}"
        )
      print(f"\nSuccessfully loaded PDF ({len(reader.pages)} pages).\n")
      return "\n\n".join(pages_text)

    # Case 2: The URL points to an HTML webpage (like Google Docs /pub)
    elif "text/html" in content_type or response.content.lstrip().startswith(
        b"<"
    ):
      soup = BeautifulSoup(response.text, "html.parser")
      # Extract clean text separated by newlines
      text = soup.get_text(separator="\n", strip=True)
      print("\nSuccessfully loaded Webpage (HTML).\n")
      return text

    else:
      print(f"Error: Unsupported content type ({content_type}).")
      return None

  except requests.exceptions.MissingSchema:
    print("Error: Invalid URL. Make sure it starts with http:// or https://")
  except requests.exceptions.RequestException as e:
    print(f"Network or HTTP error: {e}")
  except pypdf.errors.PdfReadError:
    print("Error: Could not read the PDF file.")

  return None


def save_on_file(text_content):
  file_name = input("Enter a file name (e.g., output.txt): ").strip()
  try:
    with open(file_name, "w", encoding="utf-8") as file:
      file.write(text_content)
    print("SAVED!")
  except Exception as e:
    print(f"[ERROR] Could not save file: {e}")


def main():
  choice = input(
      "Options:\n 1. Save text to file.\n 2. Print on Prompt.\n 3. Both.\n 4. Load SAVED File.\n ... : "
  ).strip()

  if choice in {"4"}:
    #load_file("F_F_.txt")
    #load_file("sucessfull_001.txt")
    load_file("sucessfull_002.txt")
    return True
  if choice not in {"1", "2", "3"}:
    print("Invalid option. Please choose 1, 2, or 3.")
    return

  content = fetch_content_from_url()
  if content is None:
    return

  if choice in {"2", "3"}:
    print(content)
  if choice in {"1", "3"}:
    save_on_file(content)


if __name__ == "__main__":
  main()
