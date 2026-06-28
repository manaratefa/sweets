import re

html_file = r"c:\Users\dell\Desktop\NEW MENU\index.html"
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

def get_icon(name):
    if any(k in name for k in ['تورته', 'تورتة', 'كيك', 'جاتوه', 'جاتوكس', 'ريد فيلفت']):
        return 'fa-cake-candles'
    elif any(k in name for k in ['رز بلبن', 'كشرى', 'ام على', 'طاجن']):
        return 'fa-bowl-food'
    elif any(k in name for k in ['قشطوطه', 'قشططة', 'تريفل', 'هاف بوله', 'كريمة']):
        return 'fa-ice-cream'
    elif any(k in name for k in ['بسبوسه', 'كنافه', 'جلاش', 'بسيمه', 'لينزا', 'مدلعه', 'روانى']):
        return 'fa-star-and-crescent'
    elif any(k in name for k in ['اكلير', 'سويسرول', 'ديسباسيتو', 'ديسباستو', 'فترول', 'مولتن', 'بلح الشام', 'صوابع زينب', 'رموش', 'تشيز']):
        return 'fa-cookie-bite'
    elif any(k in name for k in ['مشكل', 'حبيبه']):
        return 'fa-star'
    else:
        return 'fa-star' # default

def replacer(match):
    name = match.group(1).strip()
    if '<i class=' in name:
        return f'<span class="item-name">{name}</span>'
    icon = get_icon(name)
    return f'<span class="item-name"><i class="fa-solid {icon} item-icon"></i> {name}</span>'

new_content = re.sub(r'<span class="item-name">(.*?)</span>', replacer, content)

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Icons updated successfully!")
