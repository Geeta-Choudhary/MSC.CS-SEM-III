
fuzzy_set = {
    'x1': 0.1,
    'x2': 0.4,
    'x3': 0.7,
    'x4': 0.9
}


lambda_threshold = 0.5


lambda_cut = list(filter(lambda item: item[1] >= lambda_threshold, fuzzy_set.items()))

 
print("Original Fuzzy Set:", fuzzy_set)
print("Lambda Cut (λ >= 0.5):", dict(lambda_cut))
