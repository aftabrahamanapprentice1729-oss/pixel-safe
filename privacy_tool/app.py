import os
import zipfile
from flask import Flask, request, send_file, render_template
from PIL import Image, ImageEnhance, ExifTags
from io import BytesIO
from PIL.ExifTags import TAGS, GPSTAGS

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 

def get_decimal_from_dms(dms, ref):
    """Helper to convert (Degrees, Minutes, Seconds) to Decimal format."""
    degrees = dms[0]
    minutes = dms[1]
    seconds = dms[2]
    
    decimal = degrees + (minutes / 60.0) + (seconds / 3600.0)
    
    if ref in ['S', 'W']:
        decimal = -decimal
    return decimal

def get_exif_data(image):
    exif_data = image._getexif()
    if not exif_data:
        return "No hidden metadata found in this image."

    report = ["=== 🕵️ IMAGE PRIVACY REPORT ==="]
    
    # Initialize variables for GPS
    lat = None
    lon = None

    for tag_id, value in exif_data.items():
        tag_name = TAGS.get(tag_id, tag_id)

        # 1. Skip Binary/Unreadable Garbage
        if tag_name == "MakerNote" or tag_name == "UserComment":
            continue
        if isinstance(value, bytes) and len(value) > 50:
            continue # Skip long binary strings

        # 2. Decode bytes to string if possible
        if isinstance(value, bytes):
            try:
                value = value.decode()
            except:
                value = "(Binary Data)"

        # 3. Handle GPS Data specifically
        if tag_name == "GPSInfo":
            report.append("\n--- 🌍 LOCATION DATA FOUND ---")
            gps_data = {}
            for t in value:
                sub_tag = GPSTAGS.get(t, t)
                gps_data[sub_tag] = value[t]
            
            # Try to calculate actual coordinates
            try:
                if 'GPSLatitude' in gps_data and 'GPSLongitude' in gps_data:
                    lat = get_decimal_from_dms(gps_data['GPSLatitude'], gps_data['GPSLatitudeRef'])
                    lon = get_decimal_from_dms(gps_data['GPSLongitude'], gps_data['GPSLongitudeRef'])
                    
                    report.append(f"Latitude: {lat}")
                    report.append(f"Longitude: {lon}")
                    report.append(f"Google Maps Link: https://www.google.com/maps?q={lat},{lon}")
            except Exception as e:
                report.append(f"Could not decode exact coordinates: {e}")
            
            continue # Don't print the raw GPS dictionary

        # 4. Standard formatting for everything else
        report.append(f"{tag_name}: {value}")

    return "\n".join(report)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/process-privacy', methods=['POST'])
def process_privacy():
    file = request.files.get('file')
    if not file: return "No file", 400

    try:
        img = Image.open(file.stream)
        
        # 1. Extract Data BEFORE cleaning
        exif_text = get_exif_data(img)
        
        # 2. Create Clean Image
        if img.mode in ("RGBA", "P"): img = img.convert("RGB")
        clean_img_io = BytesIO()
        img.save(clean_img_io, 'JPEG', quality=85, optimize=True)
        clean_img_io.seek(0)

        # 3. Create ZIP file (Clean Image + Data Text)
        zip_buffer = BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w') as zf:
            zf.writestr(f"clean_{file.filename.split('.')[0]}.jpg", clean_img_io.read())
            zf.writestr("extracted_data.txt", exif_text)
        
        zip_buffer.seek(0)

        return send_file(
            zip_buffer,
            mimetype='application/zip',
            as_attachment=True,
            download_name='privacy_protected_files.zip'
        )
    except Exception as e:
        return f"Error: {e}", 500

@app.route('/process-enhance', methods=['POST'])
def process_enhance():
    file = request.files.get('file')
    if not file: return "No file", 400

    try:
        img = Image.open(file.stream)
        if img.mode in ("RGBA", "P"): img = img.convert("RGB")

        # 1. Enhance Contrast (De-haze)
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.5) # Increase contrast by 50%

        # 2. Enhance Sharpness (Clarity)
        enhancer = ImageEnhance.Sharpness(img)
        img = enhancer.enhance(1.8) # Increase sharpness significantly

        img_io = BytesIO()
        img.save(img_io, 'JPEG', quality=90)
        img_io.seek(0)

        return send_file(
            img_io,
            mimetype='image/jpeg',
            as_attachment=True,
            download_name=f"enhanced_{file.filename.split('.')[0]}.jpg"
        )
    except Exception as e:
        return f"Error: {e}", 500

if __name__ == '__main__':
    app.run(debug=True)