"""Every language must carry every source string, translated."""
import json
import sys
LANGUAGES = ("de", "fr", "es")
def load(code):
  return json.load(open(f"locales/{code}.json"))
def main():
  source = load("en")
  failures = []
  for code in LANGUAGES:
    target = load(code)
    for key in sorted(source):
      if key not in target:
        failures.append(f'{code}.json: missing "{key}"')
      elif not target[key].strip():
        failures.append(f'{code}.json: "{key}" is empty')
      elif target[key] == source[key]:
        failures.append(f'{code}.json: "{key}" is still the English text')
  if failures:
    print("Locale problems:")
    for failures in failures:
      print(f"- {failures}")
    sys.exit(1)
  print(f"All {len(LANGUAGES)} translations carry all {len(source)} strings")
if __name__ == "__main__":
  main()
  
