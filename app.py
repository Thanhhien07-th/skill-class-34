HOC_PHI = 50000  

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    if not ma_lop or not ma_sv:
        return False
    
    for item in lop:
        if item["ma"] == ma_lop:
            if ma_sv in item["ds_sv"]:
                return False
            if len(item["ds_sv"]) >= item["si_so"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    tong_hoc_phi = 0
    for l in lop:
        so_sv = len(l["ds_sv"])
        print(f"[{l['ma']}] {l['ten']} - Đã đăng ký: {so_sv}/{l['si_so']}")
        tong_hoc_phi += so_sv * HOC_PHI
    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    l_cu = None
    l_moi = None
    for l in lop:
        if l["ma"] == lop_cu:
            l_cu = l
        if l["ma"] == lop_moi:
            l_moi = l

    if l_cu is None or l_moi is None:
        return False
    if lop_cu == lop_moi:
        return False
    if ma_sv not in l_cu["ds_sv"]:
        return False
    if len(l_moi["ds_sv"]) >= l_moi["si_so"]:
        return False
    if ma_sv in l_moi["ds_sv"]:
        return False

    l_cu["ds_sv"].remove(ma_sv)
    l_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")