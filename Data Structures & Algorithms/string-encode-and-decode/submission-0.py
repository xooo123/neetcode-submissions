import base64
import json
class Solution:

    def encode(self, strs: List[str]) -> str:
        sen= json.dumps(strs)
        byte_msg = sen.encode('utf-8')
        secret_key= 'fuckyou'
        secret_key_byte= secret_key.encode('utf-8')
        res= []
        for i, byte in enumerate(byte_msg):
            key_byte = secret_key_byte[i % len(secret_key_byte)]
            encrypt_sen= byte ^ key_byte
            res.append(encrypt_sen)
            
        byte_res= bytes(res)
        encoded = base64.b64encode(byte_res)

        encoded_string= encoded.decode("utf-8")
        return encoded_string



    def decode(self, s: str) -> List[str]:
        decoded = base64.b64decode(s)
        res= []
        secret_key= 'fuckyou'
        secret_key_byte= secret_key.encode('utf-8')
        for i, byte in enumerate(decoded):
            key_byte = secret_key_byte[i % len(secret_key_byte)]
            encrypt_sen= byte ^ key_byte
            res.append(encrypt_sen)
        byte_res= bytes(res)
        decoded_msg = byte_res.decode('utf-8')
        decoded_string=   json.loads(decoded_msg)


        return decoded_string