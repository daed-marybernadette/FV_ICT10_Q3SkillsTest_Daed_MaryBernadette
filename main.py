from pyscript import document

def verify_account(username, password): # Function to verify account creation requirements
	"""
	Verifies all required conditions for account creation.
	Returns a tuple (is_valid, message)
	""" # Check if username and password are provided
	# Check username - must be at least 7 characters
	if len(username) < 7:
		chars_needed = 7 - len(username)
		return False, f"Your username is too short. Add at least {chars_needed} more character(s) to proceed."
	
	# Check password length - must be at least 10 characters
	if len(password) < 10:
		chars_needed = 10 - len(password)
		return False, f"Your password is too short. Add at least {chars_needed} more character(s) to proceed."
	
	# Check password - must contain at least one letter
	if not any(char.isalpha() for char in password):
		return False, "Your password must contain at least one letter."
	
	# Check password - must contain at least one number
	if not any(char.isdigit() for char in password):
		return False, "Your password must contain at least one number."
	
	return True, f"Account created successfully! Welcome, {username}!"

def on_submit(e): 
	"""Handle form submission""" # Prevent default form submission behavior
	if e:
		e.preventDefault()
	
	username = document.getElementById("username").value
	password = document.getElementById("password").value
	result_box = document.getElementById("result-box")
	
	# Clear previous classes
	result_box.className = ""
	
	# Verify account requirements
	is_valid, message = verify_account(username, password)
	
	result_box.style.display = "block"
	
	if is_valid:
		result_box.className = "success"
		result_box.innerHTML = message
	else:
		result_box.className = "error"
		result_box.innerHTML = f"{message}<br><span style='font-size: 14px; margin-top: 10px; display: block;'>Try again</span>"
