import numpy as np
from django.shortcuts import render

def correlation(request):
    result = None
    lags = []

    if request.method == "POST":
        choice = request.POST.get("type")
        x = list(map(float, request.POST.get("x").split()))
        N = len(x)

        if choice == "auto":
            result = []
            for k in range(N):
                val = sum(x[n] * x[n+k] for n in range(N-k)) / N
                result.append(round(val, 4))
                lags.append(k)

        elif choice == "cross":
            y = list(map(float, request.POST.get("y").split()))

            result = []
            for k in range(N):
                val = sum(x[n] * y[n+k] for n in range(N-k)) / N
                result.append(round(val, 4))
                lags.append(k)

    return render(request, "correlation.html", {
        "result": result,
        "lags": lags
    })