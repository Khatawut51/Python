total_pages = int(input("total pages:"))
ream_size = 500

full_reams = total_pages // ream_size
remaining_pages = total_pages % ream_size

print(f"Full reams: {full_reams}")
print(f"Remaining pages: {remaining_pages}")