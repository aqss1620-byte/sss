import razorpay
from django.conf import settings
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

def initiate_payment(request):
    currency = 'INR'
    amount = 9900  # $99.00
    
    # Check for Mock Mode (Placeholder Keys)
    if settings.RAZORPAY_KEY_ID.startswith('rzp_test_YOUR_KEY') or settings.RAZORPAY_KEY_SECRET.startswith('YOUR_SECRET'):
        # Return Fake Order for Dev Mode
        return JsonResponse({
            'id': 'order_mock_1234567890', 
            'amount': amount,
            'currency': currency,
            'key': settings.RAZORPAY_KEY_ID
        })

    # Create Razorpay Client
    try:
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        
        # Create Order
        payment_data = {
            'amount': amount,
            'currency': currency,
            'payment_capture': '1'
        }
        order = client.order.create(data=payment_data)
        
        return JsonResponse({
            'id': order['id'],
            'amount': order['amount'],
            'currency': order['currency'],
            'key': settings.RAZORPAY_KEY_ID
        })
    except Exception as e:
        print(f"Razorpay Error: {e}")
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def payment_success(request):
    if request.method == 'POST':
        try:
            # Parse JSON data from fetch request
            import json
            data = json.loads(request.body)
            payment_id = data.get('razorpay_payment_id', '')
            order_id = data.get('razorpay_order_id', '')
            signature = data.get('razorpay_signature', '')

            params_dict = {
                'razorpay_order_id': order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            }

            # Create client just for verification (uses keys from settings)
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            
            # Verify signature
            client.utility.verify_payment_signature(params_dict)
            
            # Set premium flag in session
            request.session['is_premium'] = True
            
            return JsonResponse({'status': 'success', 'message': 'Welcome to the Ultra Spectrum.'})
        except Exception as e:
            print(f"Signature Verification Failed: {e}")
            return JsonResponse({'status': 'failed', 'error': 'Signature Mismatch'})

    return JsonResponse({'status': 'failed'})
