"""
Gradio Panel - Virtual Try-On Window (runs as separate process)
"""
import webview

if __name__ == "__main__":
    webview.create_window("IDM-VTON", "https://yisol-idm-vton.hf.space", width=1200, height=800)
    webview.start()