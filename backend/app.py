from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)  # Enable CORS

@app.route('/api/contact', methods=['POST'])
def contact():
    data = request.json
    name = data.get('name', '').strip()
    phone = data.get('phone', '').strip()
    inquiry_type = data.get('inquiryType', '').strip()
    message = data.get('message', '').strip()

    errors = {}

    if not name:
        errors['name'] = 'نام و نام خانوادگی الزامی است.'
    if not phone:
        errors['phone'] = 'شماره تماس الزامی است.'
    if inquiry_type not in ['تجهیزات تشخیصی', 'تجهیزات درمانی', 'تجهیزات جراحی', 'تجهیزات کلینیک']:
        errors['inquiryType'] = 'لطفا نوع تجهیزات مورد نظر را انتخاب کنید.'
    if not message:
        errors['message'] = 'لطفا توضیحات خود را بنویسید.'

    if errors:
        return jsonify({'success': False, 'errors': errors}), 400

    # TODO: Here you can save data to a database or send an email
    return jsonify({'success': True, 'message': 'پیام شما با موفقیت ارسال شد. ممنون از تماس شما!'}), 200


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))  # ✅ Render sets PORT dynamically
    app.run(host="0.0.0.0", port=port, debug=True)
