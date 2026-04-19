document.getElementById('feedbackForm').addEventListener('submit', function (e) {
    // Prevent the form from submitting by default
    e.preventDefault();

    // Clear previous error messages
    const errorElements = document.querySelectorAll('.error');
    errorElements.forEach(el => el.textContent = '');

    let isValid = true;

    // 1. Student Name Validation
    const name = document.getElementById('studentName').value.trim();
    if (name === "") {
        document.getElementById('nameError').textContent = "Student Name is required.";
        isValid = false;
    }

    // 2. Email Validation (Regex for proper format)
    const email = document.getElementById('email').value.trim();
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailPattern.test(email)) {
        document.getElementById('emailError').textContent = "Please enter a valid email address.";
        isValid = false;
    }

    // 3. Mobile Number Validation (Digits only, usually 10 digits)
    const mobile = document.getElementById('mobile').value.trim();
    const mobilePattern = /^\d+$/; 
    if (mobile === "" || !mobilePattern.test(mobile)) {
        document.getElementById('mobileError').textContent = "Mobile Number must contain digits only.";
        isValid = false;
    }

    // 4. Department Validation
    const dept = document.getElementById('department').value;
    if (dept === "") {
        document.getElementById('deptError').textContent = "Please select a department.";
        isValid = false;
    }

    // 5. Gender Validation (At least one selected)
    const gender = document.querySelector('input[name="gender"]:checked');
    if (!gender) {
        document.getElementById('genderError').textContent = "Please select your gender.";
        isValid = false;
    }

    // 6. Feedback Comments Validation (Not blank + min 10 words)
    const comments = document.getElementById('comments').value.trim();
    const wordCount = comments.split(/\s+/).filter(word => word.length > 0).length;

    if (comments === "") {
        document.getElementById('commentError').textContent = "Feedback cannot be blank.";
        isValid = false;
    } else if (wordCount < 10) {
        document.getElementById('commentError').textContent = `Minimum 10 words required. (Current: ${wordCount})`;
        isValid = false;
    }

    // If all validations pass
    if (isValid) {
        alert("Form submitted successfully!");
        // You can actually submit the form here if needed:
        // this.submit(); 
    }
});