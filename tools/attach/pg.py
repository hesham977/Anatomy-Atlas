import sys,cv2,numpy as np
from paint import pic
a=[pic(k) for k in sys.argv[2:]]; cv2.imwrite(sys.argv[1],np.vstack([np.hstack(a[i:i+2]) for i in range(0,len(a),2)]),[cv2.IMWRITE_JPEG_QUALITY,88])
