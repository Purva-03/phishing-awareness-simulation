
from flask import Flask, render_template_string, request, jsonify
from datetime import datetime
import pandas as pd
import os

app = Flask(__name__)

# Excel output file
EXCEL_FILE = "phishing/demo_submissions.xlsx"


html_template = """
<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>GiftCart | New Year Special Offer</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>

:root {
    --primary: #635bff;
    --dark: #191a2e;
    --muted: #777b8e;
    --background: #f5f6fb;
    --border: #e8e9f0;
    --success: #16865c;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Inter', sans-serif;
    background: var(--background);
    color: var(--dark);
    line-height: 1.6;
}

.navbar {
    background: white;
    padding: 17px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 2px 15px rgba(0,0,0,0.04);
}

.logo {
    font-size: 24px;
    font-weight: 800;
    color: var(--primary);
}

.logo span {
    color: var(--dark);
}

.nav-links {
    display: flex;
    gap: 28px;
    color: var(--muted);
    font-size: 13px;
    font-weight: 600;
}

.cart {
    background: #f0efff;
    color: var(--primary);
    padding: 9px 16px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: 700;
}

.hero {
    max-width: 1120px;
    margin: 25px auto;
    padding: 35px;
    border-radius: 18px;
    color: white;
    background: linear-gradient(120deg, #625bff, #9b68ef);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
}

.hero h1 {
    font-size: 29px;
    margin-bottom: 7px;
}

.hero p {
    font-size: 14px;
    opacity: 0.9;
}

.offer-tag {
    background: white;
    color: var(--primary);
    padding: 10px 18px;
    border-radius: 30px;
    font-weight: 800;
    font-size: 12px;
    white-space: nowrap;
}

.container {
    max-width: 1120px;
    margin: 0 auto 50px;
    padding: 0 20px;
}

.breadcrumb {
    font-size: 12px;
    color: var(--muted);
    margin-bottom: 18px;
}

.checkout-grid {
    display: grid;
    grid-template-columns: 1.5fr 0.85fr;
    gap: 24px;
    align-items: start;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid var(--border);
    margin-bottom: 20px;
}

.product {
    display: grid;
    grid-template-columns: 220px 1fr;
    gap: 25px;
    align-items: center;
}

.product-image {
    background: #f7f7fb;
    border-radius: 14px;
    padding: 15px;
    text-align: center;
}

.product-image img {
    width: 100%;
    max-height: 230px;
    object-fit: contain;
}

.product-info h2 {
    font-size: 23px;
    margin: 10px 0;
}

.rating {
    color: #e7a32d;
    font-size: 13px;
}

.price {
    font-size: 27px;
    font-weight: 800;
    color: var(--primary);
    margin: 12px 0;
}

.old-price {
    font-size: 14px;
    color: #999;
    text-decoration: line-through;
    font-weight: 400;
}

.discount {
    background: #e8f8ef;
    color: var(--success);
    padding: 5px 9px;
    border-radius: 5px;
    font-size: 11px;
    font-weight: 700;
}

.features {
    list-style: none;
    margin-top: 12px;
}

.features li {
    font-size: 13px;
    color: #666b7b;
    margin: 7px 0;
}

.features li::before {
    content: "✓";
    color: var(--success);
    font-weight: bold;
    margin-right: 9px;
}

.section-title {
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 18px;
}

.demo-note {
    background: #fff8e8;
    border: 1px solid #f5dfaa;
    color: #805b12;
    padding: 13px;
    border-radius: 9px;
    font-size: 12px;
    margin-bottom: 18px;
}

.input-group {
    margin-bottom: 16px;
}

.input-group label {
    display: block;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 7px;
}

.input-group input,
.input-group select {
    width: 100%;
    padding: 13px;
    border: 1px solid var(--border);
    border-radius: 8px;
    font-family: inherit;
    font-size: 13px;
    background: white;
    outline: none;
}

.input-group input:focus,
.input-group select:focus {
    border-color: var(--primary);
}

.expiry-row {
    display: flex;
    gap: 12px;
}

.btn {
    display: block;
    width: 100%;
    padding: 14px;
    border: none;
    border-radius: 9px;
    background: var(--primary);
    color: white;
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    transition: 0.3s;
}

.btn:hover {
    background: #4941dc;
    transform: translateY(-1px);
}

.btn:disabled {
    opacity: 0.7;
    cursor: not-allowed;
    transform: none;
}

.order-row {
    display: flex;
    justify-content: space-between;
    margin: 12px 0;
    font-size: 13px;
    color: var(--muted);
}

.order-total {
    border-top: 1px solid var(--border);
    padding-top: 15px;
    font-size: 17px;
    font-weight: 800;
    color: var(--dark);
}

.security {
    text-align: center;
    color: var(--muted);
    font-size: 11px;
    margin-top: 15px;
}

.awareness {
    border-left: 4px solid #f0ad36;
    background: #fff9ed;
}

.awareness h3 {
    font-size: 16px;
    margin-bottom: 8px;
}

.awareness p {
    font-size: 12px;
    color: #71654c;
}

.text-btn {
    margin-top: 12px;
    border: none;
    background: transparent;
    color: #a16b10;
    font-weight: 700;
    cursor: pointer;
    font-size: 12px;
}

.red-flags {
    display: none;
    margin-top: 15px;
    padding-top: 12px;
    border-top: 1px solid #eeddbb;
}

.red-flags ul {
    padding-left: 20px;
    font-size: 12px;
    color: #71654c;
}

.red-flags li {
    margin: 7px 0;
}

.result {
    display: none;
    margin-top: 15px;
    padding: 15px;
    background: #e8f8ef;
    color: #176b49;
    border-radius: 9px;
    font-size: 13px;
}

.error {
    display: none;
    margin-top: 15px;
    padding: 15px;
    background: #fff0f0;
    color: #a22;
    border-radius: 9px;
    font-size: 13px;
}

.footer {
    text-align: center;
    padding: 25px;
    color: var(--muted);
    font-size: 11px;
}

@media(max-width: 750px) {

    .checkout-grid {
        grid-template-columns: 1fr;
    }

    .product {
        grid-template-columns: 1fr;
    }

    .product-image img {
        max-height: 190px;
    }

    .hero {
        flex-direction: column;
        align-items: flex-start;
        margin: 15px;
    }

    .nav-links {
        display: none;
    }
}

</style>
</head>

<body>

<!-- NAVIGATION -->

<nav class="navbar">

    <div class="logo">Gift<span>Cart.</span> 🎁</div>

    <div class="nav-links">
        <span>Home</span>
        <span>New Arrivals</span>
        <span>Special Offers</span>
    </div>

    <div class="cart">🛒 My Cart (1)</div>

</nav>


<!-- PROMOTIONAL BANNER -->

<section class="hero">

    <div>
        <h1>Celebrate the New Year! 🎉</h1>
        <p>Explore exciting promotional offers and special deals.</p>
    </div>

    <div class="offer-tag">
        SPECIAL OFFER · DEMO
    </div>

</section>


<main class="container">

    <div class="breadcrumb">
        Home / Products / Checkout
    </div>

    <div class="checkout-grid">

        <!-- LEFT COLUMN -->

        <div>

            <!-- PRODUCT DETAILS -->

            <section class="card">

                <div class="product">

                    <div class="product-image">

                        <img
                        src="https://media.ldlc.com/r1600/ld/products/00/06/06/41/LD0006064109.jpg"
                        alt="Illustrative smartphone product">

                    </div>

                    <div class="product-info">

                        <span class="discount">
                            LIMITED-TIME DEMO OFFER
                        </span>

                        <h2>iPhone 15 Pro</h2>

                        <div class="rating">
                            ★★★★★
                            <span style="color:#777">
                                4.8/5 (Demo rating)
                            </span>
                        </div>

                        <div class="price">
                            ₹1
                            <span class="old-price">₹1,34,900</span>
                        </div>

                        <ul class="features">
                            <li>Super fast and power efficient</li>
                            <li>High-resolution camera</li>
                            <li>Advanced performance</li>
                            <li>Premium smartphone experience</li>
                        </ul>

                    </div>

                </div>

            </section>


            <!-- CHECKOUT FORM -->

            <section class="card">

                <h3 class="section-title">
                    Payment Information
                </h3>

                <div class="demo-note">
                    ⚠️ Educational phishing simulation.
                    Use dummy information only. No payment will be processed.
                    The payment fields are not transmitted or stored.
                </div>

                <form id="demoForm">

                    <div class="input-group">

                        <label for="cardNum">
                            Credit Card Number
                        </label>

                        <input
                        type="text"
                        id="cardNum"
                        placeholder="Enter dummy card number"
                        inputmode="numeric"
                        maxlength="19"
                        autocomplete="off"
                        required>

                    </div>


                    <div class="input-group">

                        <label>Expiry Date</label>

                        <div class="expiry-row">

                            <select id="expiryMonth" required>

                                <option value="">Month</option>
                                <option>01</option>
                                <option>02</option>
                                <option>03</option>
                                <option>04</option>
                                <option>05</option>
                                <option>06</option>
                                <option>07</option>
                                <option>08</option>
                                <option>09</option>
                                <option>10</option>
                                <option>11</option>
                                <option>12</option>

                            </select>


                            <select id="expiryYear" required>

                                <option value="">Year</option>
                                <option>27</option>
                                <option>28</option>
                                <option>29</option>
                                <option>30</option>
                                <option>31</option>
                                <option>32</option>

                            </select>

                        </div>

                    </div>


                    <div class="input-group">

                        <label for="cvv">
                            CVV Code
                        </label>

                        <input
                        type="password"
                        id="cvv"
                        placeholder="Enter dummy CVV"
                        inputmode="numeric"
                        maxlength="4"
                        autocomplete="off"
                        required>

                    </div>


                    <div class="input-group">

                        <label for="holderName">
                            Name on Card
                        </label>

                        <input
                        type="text"
                        id="holderName"
                        placeholder="Enter dummy cardholder name"
                        autocomplete="off"
                        required>

                    </div>


                    <button type="submit" class="btn" id="submitButton">
                        Submit Details →
                    </button>

                </form>


                <div class="result" id="result">

                    <strong>Simulation completed! ✓</strong>

                    <p>
                    Your demonstration submission was recorded.
                    No payment was processed and no payment credentials
                    were transmitted or stored.
                    </p>

                </div>


                <div class="error" id="errorMessage">
                    Unable to save the demonstration record.
                    Please try again.
                </div>


                <div class="security">
                    🔒 Educational demonstration only
                </div>

            </section>

        </div>


        <!-- RIGHT COLUMN -->

        <aside>

            <!-- ORDER SUMMARY -->

            <section class="card">

                <h3 class="section-title">
                    Order Summary
                </h3>

                <div class="order-row">
                    <span>iPhone 15 Pro (Demo)</span>
                    <span>₹1.00</span>
                </div>

                <div class="order-row">
                    <span>Delivery</span>
                    <span>Free</span>
                </div>

                <div class="order-row">
                    <span>Taxes</span>
                    <span>₹0.00</span>
                </div>

                <div class="order-row order-total">
                    <span>Total</span>
                    <span>₹1.00</span>
                </div>

            </section>


            <!-- PHISHING AWARENESS -->

            <section class="card awareness">

                <h3>🛡️ Think Before You Pay!</h3>

                <p>
                    Attractive offers and familiar checkout designs
                    do not automatically make a website trustworthy.
                    Learn to identify warning signs.
                </p>

                <button
                class="text-btn"
                type="button"
                onclick="toggleFlags()">

                    Check for phishing red flags ↓

                </button>


                <div class="red-flags" id="redFlags">

                    <ul>

                        <li>
                            An unusually cheap iPhone offer.
                        </li>

                        <li>
                            Pressure to complete a payment quickly.
                        </li>

                        <li>
                            A promotional claim that seems too good to be true.
                        </li>

                        <li>
                            Security labels alone do not prove authenticity.
                        </li>

                        <li>
                            Always verify the website domain and seller.
                        </li>

                    </ul>

                </div>

            </section>

        </aside>

    </div>

</main>


<footer class="footer">

    Phishing Awareness Project · Educational Demonstration Only

    <br>

    No actual payment or collection of financial information.

</footer>


<script>

function toggleFlags() {

    const section = document.getElementById("redFlags");

    section.style.display =
        section.style.display === "block" ? "none" : "block";

}


// Submit only field-completion indicators.
// Never send the values entered in the payment fields.

document.getElementById("demoForm").addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();

        const form = this;
        const button = document.getElementById("submitButton");
        const result = document.getElementById("result");
        const error = document.getElementById("errorMessage");

        result.style.display = "none";
        error.style.display = "none";

        button.disabled = true;
        button.textContent = "Submitting...";

        const statusData = {
            card_number_completed:
                document.getElementById("cardNum").value.trim().length > 0,

            expiry_month_completed:
                document.getElementById("expiryMonth").value !== "",

            expiry_year_completed:
                document.getElementById("expiryYear").value !== "",

            cvv_completed:
                document.getElementById("cvv").value.trim().length > 0,

            cardholder_name_completed:
                document.getElementById("holderName").value.trim().length > 0
        };

        try {

            const response = await fetch("/submit", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(statusData)
            });

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error("Submission failed");
            }

            result.style.display = "block";
            button.textContent = "Demo Completed ✓";

            form.reset();

        } catch (err) {

            error.style.display = "block";
            button.disabled = false;
            button.textContent = "Submit Details →";

        }

    }
);

</script>

</body>
</html>
"""


# HOME PAGE

@app.route("/", methods=["GET"])
def home():

    return render_template_string(html_template)


# SAVE DEMONSTRATION SUBMISSION TO EXCEL

@app.route("/submit", methods=["POST"])
def submit():

    try:

        # Receive only completion indicators, never field values.
        status = request.get_json(silent=True) or {}

        data = {

            "Submission Time": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "Demo Type": "Phishing Awareness Checkout",

            "Card Number Field Completed":
                bool(status.get("card_number_completed", False)),

            "Expiry Month Field Completed":
                bool(status.get("expiry_month_completed", False)),

            "Expiry Year Field Completed":
                bool(status.get("expiry_year_completed", False)),

            "CVV Field Completed":
                bool(status.get("cvv_completed", False)),

            "Cardholder Name Field Completed":
                bool(status.get("cardholder_name_completed", False)),

            "Payment Processed": "No"

        }

        new_record = pd.DataFrame([data])

        # Preserve existing Excel records.
        if os.path.exists(EXCEL_FILE):

            existing_data = pd.read_excel(EXCEL_FILE)

            updated_data = pd.concat(
                [existing_data, new_record],
                ignore_index=True
            )

        else:

            updated_data = new_record

        # Save updated records.
        updated_data.to_excel(
            EXCEL_FILE,
            index=False,
            engine="openpyxl"
        )

        return jsonify({
            "success": True,
            "message": "Demo submission recorded successfully"
        })

    except Exception as e:

        app.logger.exception("Excel submission failed")

        return jsonify({
            "success": False,
            "message": "Unable to save submission"
        }), 500


# RUN APPLICATION

if __name__ == "__main__":

    app.run(debug=True)
