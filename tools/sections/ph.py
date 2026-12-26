import subprocess,numpy as np,cv2
def rd(n):
    b=subprocess.run(['gzip','-dc',f'raw/{n}.Z'],capture_output=True).stdout
    return np.frombuffer(b[:3*1216*2048],np.uint8).reshape(3,1216,2048).transpose(1,2,0)[:,:,::-1].copy()
