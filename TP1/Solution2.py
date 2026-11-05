total_seconds = 9875
hours = total_seconds // 3600
remain_min = total_seconds % 3600
minutes = remain_min // 60
seconds = remain_min % 60

# print(total_seconds,"seconds = ", hours , " h", minutes," min",seconds," s")
print(f"{hours}h {minutes}m {seconds}s")
rebuild = (hours*3600)+(minutes*60)+seconds
print("Check: ", rebuild == total_seconds)