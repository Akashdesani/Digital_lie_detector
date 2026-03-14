
import numpy as np
from scipy.io import wavfile

def analyze_audio(filename):
    rate, data = wavfile.read(filename)

    # Convert to mono if needed
    if len(data.shape) > 1:
        data = data[:,0]

    # Simple stress metric: signal variance
    stress_score = np.var(data)

    if stress_score > 50000000:
        result = "Lie Possible"
    elif stress_score > 20000000:
        result = "Uncertain"
    else:
        result = "Truth Likely"

    return result, stress_score
