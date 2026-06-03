import re

def parse_ris(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        data = file.readlines()

    bibliographic_records = []
    current_record = {}
    
    for line in data:
        line = line.strip()
        if not line:
            continue
            
        line = re.sub(r'^\\s*', '', line)

        if len(line) > 6 and line[2:6] == "  - ":
            key = line[:2]
            value = line[6:]
            
            if key == 'ER': 
                bibliographic_records.append(current_record)
                current_record = {}
            elif key == 'AU':
                if 'AU' not in current_record:
                    current_record['AU'] = []
                parts = value.split(", ")
                if len(parts) >= 2:
                    initials = "".join([f"{n[0]}." for n in parts[1].split()])
                    formatted_au = f"{parts[0]} {initials}"
                else:
                    formatted_au = value
                current_record['AU'].append(formatted_au)
            else:
                current_record[key] = value

    return bibliographic_records

def create_bibliographic_description(records):
    descriptions = []

    for record in records:
        authors = record.get('AU', [])
        title = record.get('T1', 'Назва невідома') 
        journal = record.get('JO', 'Журнал невідомий')
        year = record.get('PY', 'Рік невідомий')
        volume = record.get('VL', '')
        pages = record.get('SP', '')
        doi = record.get('DO', '')

        if len(authors) == 0:
            author_head = ""
            resp_statement = ""
        elif len(authors) <= 3:
            author_head = f"{authors[0]} "
            resp_statement = ", ".join(authors)
        else:
            author_head = f"{authors[0]} "
            resp_statement = f"{authors[0]} [та ін.]"

        desc = f"{author_head}{title}"
        if resp_statement:
             desc += f" / {resp_statement}"
        
        desc += f" // {journal}. {year}."
        
        if volume:
            desc += f" Вип. {volume}."
        if pages:
            desc += f" С. {pages}."
        if doi:
            desc += f" {doi}."

        descriptions.append(desc.strip())

    return "\n".join(descriptions)

def main():

    ris_file = 'S0966692325000213.ris'
    try:
        records = parse_ris(ris_file)
        description = create_bibliographic_description(records)
        print(f"Результат для {ris_file}:")
        print(description)
        print("-" * 40)
    except FileNotFoundError:
        print(f"Файл {ris_file} не знайдено в поточній директорії.")

if __name__ == '__main__':
    main()
