# Curve model
def curve(params, t):
    theta, M, X = params
    theta_r = np.deg2rad(theta)
    x = t * np.cos(theta_r) - np.exp(M * np.abs(t)) * np.sin(0.3*t) * np.sin(theta_r) + X
    y = 42 + t * np.sin(theta_r) + np.exp(M * np.abs(t)) * np.sin(0.3*t) * np.cos(theta_r)
    return np.stack([x, y], axis=1)

# Loss and fitting
def L1_loss(params):
    predicted = curve(params, t_points)
    return np.sum(np.abs(data - predicted))

result = minimize(L1_loss, init_guess, bounds=bounds, method='L-BFGS-B')
