"""Test to reproduce the EncodedFile mode issue"""
import sys
import os

def test_encoded_file_mode():
    """Test that EncodedFile.mode doesn't include 'b' for binary"""
    from _pytest.capture import EncodedFile
    import io
    
    # Create a binary buffer
    binary_buffer = io.BytesIO()
    binary_buffer.mode = 'rb+'
    
    # Wrap it in EncodedFile
    encoded_file = EncodedFile(binary_buffer, 'utf-8')
    
    # The mode should not include 'b' since EncodedFile only accepts str
    print(f"EncodedFile.mode: {encoded_file.mode}")
    assert 'b' not in encoded_file.mode, f"EncodedFile.mode should not contain 'b', got: {encoded_file.mode}"
    
    # Test that write() accepts str
    encoded_file.write("test string")
    
    # Test that write() rejects bytes
    try:
        encoded_file.write(b"test bytes")
        assert False, "write() should reject bytes"
    except TypeError:
        pass  # Expected

def test_youtube_dl_scenario():
    """Test the youtube-dl scenario where it checks mode for 'b'"""
    from _pytest.capture import EncodedFile
    import io
    
    # Simulate what youtube-dl does
    binary_buffer = io.BytesIO()
    binary_buffer.mode = 'rb+'
    
    encoded_file = EncodedFile(binary_buffer, 'utf-8')
    
    # youtube-dl checks if 'b' is in mode to decide whether to write bytes or str
    if 'b' in encoded_file.mode:
        # youtube-dl would try to write bytes
        try:
            encoded_file.write(b"[generic] example: Requesting header\n")
            assert False, "Should have raised TypeError"
        except TypeError as e:
            print(f"Error (expected with current code): {e}")
    else:
        # youtube-dl would write str
        encoded_file.write("[generic] example: Requesting header\n")
        print("Successfully wrote string")

if __name__ == '__main__':
    test_encoded_file_mode()
    test_youtube_dl_scenario()
