def convert_file_to_vcf(input_filename="contacts.txt", output_filename="leads.vcf"):
    try:
        with open(input_filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found in the current directory.")
        return

    vcf_entries = []
    current_name = None
    current_phone = None

    for line in lines:
        line = line.strip()
        if not line or "Lead Contact List" in line:
            continue
        
        # Check if line is a numbered entry (e.g., "1. Test User 1")
        if ". " in line and line.split(".")[0].isdigit():
            # Save the previous contact before starting a new one
            if current_name and current_phone:
                vcf_entries.append(generate_vcard(current_name, current_phone))
                current_phone = None
            
            # Extract name (ignoring the number prefix)
            current_name = line.split(". ", 1)[1]
            
        elif line.startswith("Phone:"):
            current_phone = line.replace("Phone:", "").strip()

    # Append the last contact in the file
    if current_name and current_phone:
        vcf_entries.append(generate_vcard(current_name, current_phone))

    # Write all entries to the output .vcf file
    if vcf_entries:
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write("\n".join(vcf_entries))
        print(f"Successfully generated '{output_filename}' with {len(vcf_entries)} contacts!")
    else:
        print("No valid contacts were found to convert.")

def generate_vcard(name, phone):
    """Helper function to format a single vCard entry (v3.0 format)."""
    return f"""BEGIN:VCARD
VERSION:3.0
FN:{name}
N:;{name};;;
TEL;TYPE=CELL:{phone}
END:VCARD"""

# --- Run the script ---
if __name__ == "__main__":
    # Make sure your input text file is named 'contacts.txt' 
    # and placed in the same folder as this script.
    convert_file_to_vcf("contacts.txt", "leads.vcf")
