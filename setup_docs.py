import os

# Create the docs directory if it doesn't exist
os.makedirs('docs', exist_ok=True)

documents = {
    "blender_manual.txt": """
    The UltraBlend 3000 represents the pinnacle of kitchen technology. This high-performance blender features a 1500-watt motor capable of crushing ice and frozen fruit in seconds. 
    Regarding the UltraBlend 3000 warranty, the product is covered by a comprehensive 2-year limited warranty from the date of purchase. This warranty covers all mechanical defects and motor failures. 
    However, it does not cover accidental damage or normal wear and tear on the blades. To ensure longevity, always clean the jar immediately after use. 
    The blender offers ten distinct speed settings, ranging from low stir to high-speed liquify. Safety is our priority, so the motor will not engage unless the lid is securely locked in place. 
    Store the unit in a cool, dry place. For replacement parts, contact our official support center directly through the website portal.
    """,
    
    "maintenance_guide.txt": """
    Maintaining your appliances ensures they run efficiently for years. For the UltraBlend 3000, we recommend a deep clean of the blade assembly once every month. 
    If you encounter technical issues, users often ask how to schedule maintenance. To schedule maintenance for UltraBlend 3000, you must use the official HomeTech mobile app or visit our website. 
    Once logged in, navigate to the 'Service' tab and select an available time slot for a remote diagnostic or a physical mail-in repair. 
    Regular maintenance prevents motor overheating and maintains blade sharpness. Always unplug the device before performing any physical inspections. 
    Our certified technicians are available Monday through Friday to assist with complex hardware adjustments. 
    Keep your firmware updated via the app to receive the latest efficiency improvements and safety patches.
    """,
    
    "hr_policy.txt": """
    The GlobalCorp Employee Handbook outlines the benefits and expectations for all full-time staff members. A core component of our culture is work-life balance. 
    Therefore, how many paid leaves do employees get? Under the current policy, all full-time employees are entitled to 20 days of paid annual leave per calendar year. 
    This leave accrues on a monthly basis and can be carried over to the following year, up to a maximum of 10 days. 
    In addition to annual leave, we provide 10 days of sick leave and 3 days of personal leave. 
    All leave requests must be submitted through the HR portal at least two weeks in advance. 
    Managers are encouraged to approve requests provided they do not conflict with major project deadlines or seasonal peak periods. 
    Bereavement leave and parental leave are handled under separate specific policies within the employee dashboard.
    """,
    
    "returns_policy.txt": """
    Our return policy is designed to be fair and transparent for all customers. If you are not satisfied with your purchase, you may return the item within 30 days of delivery. 
    A common concern is how long do returns take to process refunds. Once the returned item is received at our warehouse and inspected for quality, the refund process begins. 
    Generally, returns take 5-7 business days to process refunds back to the original payment method. 
    Please note that shipping costs are non-refundable unless the item arrived damaged or defective. 
    Ensure that the product is in its original packaging and includes all accessories to avoid a restocking fee. 
    Once the refund is issued, you will receive an automated email confirmation. 
    Depending on your bank, it may take an additional 2-3 days for the funds to appear in your account balance.
    """,
    
    "grill_features.txt": """
    The SafeGrill Pro is designed for indoor and outdoor versatility, emphasizing user safety above all else. 
    The grill utilizes infrared heating technology to ensure even cooking without the need for charcoal or gas. 
    One of the most frequently asked questions is: Does SafeGrill have auto-shutoff? Yes, the SafeGrill includes a built-in auto-shutoff safety feature. 
    This sensor triggers an immediate power-down if the grill exceeds a safe internal temperature or if it has been left idle for more than 60 minutes. 
    The non-stick surface is PFOA-free and dishwasher safe, making cleanup effortless. 
    The handles are stay-cool to the touch, preventing accidental burns during high-heat cooking sessions. 
    The digital display allows for precise temperature control, adjustable in 5-degree increments. 
    Always ensure the drip tray is emptied after every use to prevent grease fires and maintain the efficiency of the heating elements.
    """
}

for filename, content in documents.items():
    with open(os.path.join('docs', filename), 'w') as f:
        f.write(content.strip())

print("Successfully created 'docs/' folder with 5 dummy files.")