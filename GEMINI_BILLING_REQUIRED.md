# ⚠️ Gemini API Billing Requirement

You encountered the following error when trying to generate images with Gemini:
`Imagen API is only accessible to billed users at this time.`

## What this means
Google's Imagen 3 and Imagen 4 models (used for high-quality image generation) are **paid features** or require a **billing account** to be linked to your project, even if you have free credits.

## How to Fix

1. **Go to Google Cloud Console**:
   - Visit [Google Cloud Console](https://console.cloud.google.com/)
   - Select the project associated with your API key.

2. **Enable Billing**:
   - Go to "Billing" in the sidebar.
   - Link a payment method / credit card.
   - *Note: Google often provides $300 in free credits for new accounts.*

3. **Or Check AI Studio**:
   - Visit [Google AI Studio](https://aistudio.google.com/)
   - Check your plan settings.

## Alternatives (Free)

If you do not wish to enable billing, you can continue to use the other modes in **Desimorph**:

1. **Local GPU Mode** (Green Button)
   - Completely free
   - Unlimited generations
   - Runs on your own hardware

2. **HuggingFace API** (Blue Button)
   - Free (limited speed)
   - No credit card required usually
