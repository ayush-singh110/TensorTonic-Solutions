import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """
    # Write code here
    grad=np.asarray(grad,dtype=float)
    m=np.asarray(m,dtype=float)
    v=np.asarray(v,dtype=float)
    param=np.asarray(param,dtype=float)
    mt=np.add(beta1*m,(1-beta1)*grad)
    vt=np.add(beta2*v,(1-beta2)*np.square(grad))
    mth=mt/(1-pow(beta1,t))
    vth=vt/(1-pow(beta2,t))
    p=np.subtract(param,lr*(mth/(np.sqrt(vth)+eps)))
    return (p,mt,vt)
    
    