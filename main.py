
roy1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
roy2 = [9, 9, 7, 6, 5, 4, 4, 2, 1]

res1 = roy1 + roy2
print(res1)

res2 = set(res1)
res3 = list(res2)
print(res3)


s2 = [1, 2, 3, 4, 5, 6, 7, 8, 9]

print(s2)

s2_res = []
s2_2_res = []

for s2 in range(2, 9, 2):
    s2_res = s2
    print(s2_res)

print("---")

for s2_2_res in range(1, 9, 2):
    s2 = s2_2_res
    print(s2_2_res)


s3 = [1, 1, 1, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 6, 7, 8, 8, 9, 1, 1]
print(f"Asli: {s3}")

res2_s3 = s3.count(s3[0])
res3_s3 = s3.count(s3[3])
res4_s3 = s3.count(s3[5])
res5_s3 = s3.count(s3[8])
res6_s3 = s3.count(s3[11])
res7_s3 = s3.count(s3[13])
res8_s3 = s3.count(s3[-3])
res9_s3 = s3.count(s3[-4])
res10_s3 = s3.count(s3[-6])

print(f"[(1- {res2_s3}), (2- {res3_s3}), (3- {res4_s3}), (4- {res5_s3}), "
      f"(5- {res6_s3}), (5- {res7_s3}), (6- {res8_s3}), (7- {res9_s3}), (8- {res10_s3})]")
