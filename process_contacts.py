import csv
import json

INPUT_FILE = 'contacts.csv'
OUTPUT_FILE = 'output_group1.txt'
JSON_OUTPUT = 'output.json'

def validate_phone(phone):
    if not phone.startswith('256'):
        return False
    if len(phone) != 12:
        return False
    if not phone.isdigit():
        return False
    return True

def main():
    total_processed = 0
    valid_unique = 0
    messages_sent = 0
    duplicates_ignored = 0
    invalid_numbers = 0
    missing_names = 0
    
    seen_phones = set()
    valid_contacts = []
    
    with open(INPUT_FILE, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_processed += 1
            name = row.get('Name', '').strip()
            phone = row.get('Phone', '').strip()
            
            if not name:
                missing_names += 1
                continue
            
            if not validate_phone(phone):
                invalid_numbers += 1
                continue
            
            if phone in seen_phones:
                duplicates_ignored += 1
                continue
            
            seen_phones.add(phone)
            valid_unique += 1
            messages_sent += 1
            valid_contacts.append({'name': name, 'phone': phone})
    
    with open(OUTPUT_FILE, 'w') as f:
        for contact in valid_contacts:
            f.write(f"Sending to {contact['phone']}: Hello {contact['name']}, you are welcome to the Pahappa Programming Challenge Sprint\n")
        
        f.write(f"\n--- Summary ---\n")
        f.write(f"Total processed: {total_processed}\n")
        f.write(f"Valid unique contacts: {valid_unique}\n")
        f.write(f"Messages sent: {messages_sent}\n")
        f.write(f"Duplicates ignored: {duplicates_ignored}\n")
        f.write(f"Invalid numbers ignored: {invalid_numbers}\n")
        f.write(f"Missing names: {missing_names}\n")
    
    with open(JSON_OUTPUT, 'w') as f:
        json.dump({
            'stats': {
                'total_processed': total_processed,
                'valid_unique': valid_unique,
                'messages_sent': messages_sent,
                'duplicates_ignored': duplicates_ignored,
                'invalid_numbers': invalid_numbers,
                'missing_names': missing_names
            },
            'messages': valid_contacts
        }, f, indent=2)
    
    print(f"Processing complete!")
    print(f"Output written to {OUTPUT_FILE}")
    print(f"JSON data written to {JSON_OUTPUT}")

if __name__ == '__main__':
    main()
