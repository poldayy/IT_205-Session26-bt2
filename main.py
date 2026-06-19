'''
(1) Phân tích lỗi (Code Review)
Câu 1 — Đa hình thể hiện như thế nào trong vòng lặp?
Vòng lặp for hero in team_heroes: hero.use_ultimate() không quan tâm hero thuộc lớp Mage hay
Assassin — nó chỉ gọi cùng một tên method trên mọi đối tượng. Mỗi lớp con tự cung cấp phiên 
bản use_ultimate() riêng của mình (Mưa Sao Băng hay Ám Sát), nhưng đoạn code gọi nó hoàn toàn 
không cần biết chi tiết đó. Đây chính là Đa hình: cùng một lời gọi method nhưng hành vi thực thi 
khác nhau tùy vào kiểu thực sự của đối tượng, và nhờ Duck Typing, Python không ép interpreter kiểm 
tra kiểu trước khi gọi — chỉ cần object "biết làm" use_ultimate() là chạy được.

Câu 2 — Lỗi văng ra vào thời điểm nào, và vì sao báo lỗi muộn là thảm họa?
Với code cũ (không dùng abc), Assassin() được khởi tạo hoàn toàn bình thường ở 
giai đoạn loading — vì lúc đó Python chỉ kiểm tra __init__, không kiểm tra các method khác có tồn tại hay không. 
Lỗi NotImplementedError chỉ phát nổ tại đúng khoảnh khắc vòng lặp giao tranh gọi đến assassin.use_ultimate() — tức là giữa 
lúc trận đấu đang diễn ra. Đây là thảm họa vì: server đã tốn tài nguyên load trận, hai bên người chơi đã vào trận, 
tưởng mọi thứ ổn; đến đúng lúc cao trào (dùng chiêu cuối) thì server crash, gây mất trận đấu, mất dữ liệu trận
và trải nghiệm tệ hại hơn nhiều so với việc bị báo lỗi ngay từ đầu khi chưa ai tốn thời gian vào game.

Câu 3 — Dùng abc + @abstractmethod thì lỗi văng ra lúc nào?
Lỗi sẽ văng ra ngay tại thời điểm khởi tạo (lúc loading ván đấu), cụ thể là ngay khi gọi Assassin() 
trong dòng team_heroes = [Mage(), Assassin()]. Python sẽ ngăn việc tạo đối tượng của một class kế thừa 
ABC nếu class đó còn bất kỳ abstract method nào chưa được override, và ném TypeError: Can't instantiate 
abstract class Assassin without an implementation for abstract method 'use_ultimate'. Em đã kiểm chứng 
thực tế: lỗi xảy ra đúng ở bước Assassin(), trước cả khi chương trình in ra dòng "Tải trận đấu thành công".

Câu 4 — Nguyên lý Fail Fast thể hiện ra sao?
Fail Fast nghĩa là hệ thống nên phát hiện và báo lỗi ngay tại điểm gần nhất với nguyên nhân gốc, thay vì để 
lỗi âm thầm trôi qua rồi bùng nổ ở một chỗ xa xôi, khó truy vết. Với cách dùng thủ công raise NotImplementedError 
bên trong method, lỗi chỉ lộ ra khi method đó được gọi — có thể là rất lâu sau khi object đã được tạo và dùng ở nhiều 
nơi khác. Còn với ABC + @abstractmethod, Python kiểm tra tại đúng thời điểm class được định nghĩa và đối tượng được 
khởi tạo, chặn đứng việc tạo ra một object "không hoàn chỉnh" ngay từ gốc. Điều này biến một lỗi runtime ẩn 
(chỉ lộ khi đúng đoạn code đó chạy) thành một lỗi tường minh, xảy ra sớm và dễ debug hơn rất nhiều — đúng tinh 
thần "thất bại sớm, thất bại rõ ràng" thay vì "thất bại muộn, thất bại bí ẩn".

'''

# (2) Sửa lỗi (Refactoring)
from abc import ABC, abstractmethod

# Lớp cha: Khuôn mẫu Tướng - kế thừa từ ABC để trở thành lớp trừu tượng thực sự
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass


# Lớp con 1: Pháp Sư (Code đúng)
class Mage(Hero):
    def use_ultimate(self):
        print("Pháp Sư tung chiêu: MƯA SAO BĂNG!")


# Lớp con 2: Sát Thủ (Đã sửa: đổi tên hàm thành use_ultimate)
class Assassin(Hero):
    def use_ultimate(self):
        print("Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()