# NLHĐH - Cuối kì (Google form)

> Tự động chuyển đổi từ `NLHĐH - Cuối kì (Google form).pdf` (28 slides)

---

## Slide 1: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
NLHĐH - Cuối kì
Tổng điểm
Một tiến trình đang chạy thực hiện ở chế độ user và gọi 1 dịch vụ của hệ
điều hành, nó cần phải thực thi __________ để chuyển điều khiển sang hệ
điều hành.
một system call
một lệnh trap
một ngắt hoặc một lệnh trap
chuyển đổi (switching)
Câu trả lời đúng
một lệnh trap
Giả sử không gian địa chỉ ảo 2^32 byte, kích thước trang là 2^12 bytes và
sử dụng bảng trang 2 mức (10 bits cho mức 1 và 10 bits cho mức 2). Nếu
địa chỉ ảo là Ox00801005 ở hệ 16, thì giá trị PT1, PT2, offset là bao nhiêu
trong hệ 10
PT1 = 10; PT2 = 1; offset = 5
PT1 = 2; PT2 = 8; offset = 5
PT1 = 10; PT2 = 8; offset = 5
PT1 = 2; PT2 = 1; offset = 5
Câu trả lời đúng
PT1 = 2; PT2 = 1; offset = 5


---

## Slide 2: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Để thực thi một system call ở chế độ user, các bước thực hiện theo thứ tự
nào?
1. System call được xác định và thực hiện.
2. Put các tham số của system call vào stack
3.Ngắt xảy ra để chuyển từ chế độ user sang chế độ kernel.
4. Sau khi hoàn tất, ngắt xảy ra lần nữa để chuyển sang chế độ user.
5. Điều khiển được quay lại system call
2,3,1,5,4
1,2,3,4,5
3,2,1,4,5
2,3,1,4,5
Câu trả lời đúng
2,3,1,4,5
Giả sử rằng một máy tính với địa chỉ ảo 48 bits và địa chỉ vật lý 32 bits. Nếu
kích thước 1 trang là 8KB thì số trang ảo sẽ là ______
2^34
2^33
2^35
2^32
Câu trả lời đúng
2^35


---

## Slide 3: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Các yêu cầu truy xuất được gửi đến hàng đợi của đĩa theo thứ tự: 71, 147,
30, 4, 124, 23, 200 và 76. Giả sử rằng đầu từ đang xuất phát ở cylinder 60.
Thứ tự thực hiện sẽ như thế nào nếu sử dụng thuật toán SSF?
60, 30, 23, 4, 71, 76, 124, 147, 200
60,71, 76, 124, 147, 200, 30, 23, 4
60, 71, 76, 30, 23, 4, 124, 147, 200
60, 71, 76 ,124, 23, 4 ,30, 147, 200
Câu trả lời đúng
60, 71, 76, 30, 23, 4, 124, 147, 200
Phát biểu nào sau đây về thiết bị block là sai
Kích thước các block trong phạm vi từ 512 bytes đến 64KB
Lệnh mức thấp thường là get, put
Lưu trữ thông tin theo dãy các ký tự
Có thể đọc hoặc ghi trên từng block riêng biệt
Câu trả lời đúng
Lệnh mức thấp thường là get, put
Lưu trữ thông tin theo dãy các ký tự


---

## Slide 4: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Giả sử rằng có các trang lần lượt nạp vào bộ nhớ theo thứ tự ABCDEFGH,
bit R của các trang từ A đến H theo thứ tự như sau: 11011011. Nếu lỗi
trang xảy ra thì trang nào sẽ được thay thế nếu sử dụng thuật toán Second
chance?
Trang B
Trang D
Trang A
Trang C
Câu trả lời đúng
Trang C
Chống phân mảnh (defragmentation) là gì?
Sắp xếp lại các tiến trình trong hàng đợi để được xử lý.
Sắp xếp các tập tin trong ổ đĩa lại để chúng chiếm không gian lưu trữ liền kề
Sắp xếp lại dữ liệu trong bộ nhớ RAM
Tăng tốc độ xử lí
Câu trả lời đúng
Sắp xếp các tập tin trong ổ đĩa lại để chúng chiếm không gian lưu trữ liền kề


---

## Slide 5: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Phát biểu nào sau đây về thiết bị block là đúng?
Kích thước các block trong phạm vi từ 512 Bytes đến 64KB
Có thể đọc hoặc ghi trên từng block riêng biệt
Lệnh mức thấp thường là get, put
Lưu trữ thông tin theo dãy các ký tự.
Câu trả lời đúng
Kích thước các block trong phạm vi từ 512 Bytes đến 64KB
Có thể đọc hoặc ghi trên từng block riêng biệt
Một tiến trình thực thi code sau tạo ra bao nhiêu tiến trình?
#include <sys/types.h>
#include<unistd.h>
int main()
{ fork();
fork();
return 0;
}
8
7
3
5
Câu trả lời đúng
3


---

## Slide 6: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Nhận xét nào sau đây là đúng?
1. Lập lịch theo thuật toán SRTF có thể dẫn tới starvation CPU - tiến trình ở
trong hàng đợi quả lâu, nhưng không được cung cấp CPU để sử dụng
2. Lập lịch theo mức ưu tiên có thể dẫn tới starvation CPU
3. Giải pháp Aging có thể khắc phục được vấn đề starvation CPU.
2 và 3
1 và 3
1,2,3
1
Câu trả lời đúng
1,2,3
Phát biểu nào sau đây về BIOS là đúng?
BIOS xác định thiết bị boot bằng cách cố gắng tìm danh sách các thiết bị được
lưu trong bộ nhớ CMOS
BIOS không được lưu giữ trong flash RAM
BIOS không thể được update bởi hệ điều hành khi bugs được tìm thấy trên nó
BIOS chứa phần mềm I/O mức thấp, bao gồm các procedure để read bàn phím,
write màn hình, và thực hiện I/O Disk
Câu trả lời đúng
BIOS xác định thiết bị boot bằng cách cố gắng tìm danh sách các thiết bị được lưu
trong bộ nhớ CMOS
BIOS chứa phần mềm I/O mức thấp, bao gồm các procedure để read bàn phím,
write màn hình, và thực hiện I/O Disk


---

## Slide 7: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Khi chuyển đổi giữa các tiến trình, phần nào sau đây không cần lưu lại?
Tất cả ý trên.
Các thanh ghi
Bộ đệm TLB (Translation Lookaside Buffer)
Bộ đếm chương trình ( Program counter)
Câu trả lời đúng
Bộ đệm TLB (Translation Lookaside Buffer)
Nhận xét nào sau đây là đúng?
I. Lập lịch theo thuật toán SRTF có thể dẫn tới starvation CPU - tiến trình ở
trong hàng đợi quá lâu, nhưng không được cung cấp CPU để sử dụng.
II. Lập lịch theo thuật toán preemptive có thể dẫn tới starvation CPU.
III. Lập lịch theo thuật toán RR cho thời gian phản hồi tốt hơn so với thuật
toán FCFS
I và III
II và III
I, II và III
I
Câu trả lời đúng
I, II và III


---

## Slide 8: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Giả sử trong hệ thống file của Linux, ta có cây thư mục sau:
|-- home
| -- userx
|-- Pictures
|-- Dog
|-- Cat
|-- Documents
|-- var
Nếu hiện tại thư mục hiện hành là /home/userx/Pictures/Dog, muốn thay
đổi thư mục hiện hành sang Cat thì câu lệnh nào sau đây là sai?
cd ../Cat
cd /Pictures/Cat
cd ~/Pictures/Cat
cd /home/userx/Pictures/Cat
Câu trả lời đúng
cd /Pictures/Cat


---

## Slide 9: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Giả sử trong hệ thống file của Linux, ta có cây thư mục sau:
|-- home
| -- userx
|-- Pictures
|-- Dog
|-- Cat
|-- Documents
|-- var
Nếu hiện tại thư mục hiện hành là /home/userx/Pictures/Cat, muốn thay
đổi thư mục hiện hành sang Dog thì câu lệnh nào sau đây là sai?
cd /Pictures/Dog
cd ~/Pictures/Dog
cd /home/userx/Pictures/Dog
cd ../Dog
Khi bật nguồn, BIOS bắt đầu chạy và sau đó đọc Master Boot Record và
nhảy đến đó. Chương trình boot này sau đó kiểm tra xem partition nào của
đĩa hiện đang active. Chương trình boot làm thế nào để biết được partition
nào đang active?
Partition active cần phải được đánh dấu active trong boot sector
Partition active cần phải được đánh dấu active trong partition table
Partition active cần phải được đánh dấu active trong boot block
Partition active cần phải được đánh dấu active trong boottrap loader.
Câu trả lời đúng
Partition active cần phải được đánh dấu active trong partition table


---

## Slide 10: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Magic number trên header của file thực thi nhằm để _______ và ________
cung cấp phương thức truy cập file
kiểm tra các thuộc tính của file
ngăn chặn việc thực thi ngẫu nhiên tệp không ở định dạng này
xác định file có thể thực thi
Câu trả lời đúng
ngăn chặn việc thực thi ngẫu nhiên tệp không ở định dạng này
xác định file có thể thực thi
Khi kích thước trang(page) tăng thì vấn đề phân mảnh nội (internal
fragmentation) sẽ ______
tăng
Không có đáp án phù hợp
không thay đổi
giảm


---

## Slide 11: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Giả sử rằng một đĩa cứng với 32 head, 65536 sector/1 side. Hỏi đĩa này có
dung lượng bao nhiêu MB?
2GB
4GB
1GB
512MB
Câu trả lời đúng
1GB
Kỹ thuật DMA(Direct Memory Access) được phát minh và áp dụng trong bộ
điều khiển Đĩa, nhằm:
Tăng tốc độ tính toán cho CPU khi gặp yêu cầu vào/ ra
Tất cả đều đúng
Giảm tải cho CPU khi gặp yêu cầu vào / ra
Tăng tốc độ truy cập bộ nhớ
Câu trả lời đúng
Tất cả đều đúng


---

## Slide 12: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Trong kỹ thuật Bộ nhớ ảo. Để thay thế trang, bit Reference(R) được sử dụng
trong thuật toán:
NRU
Second Chance
FIFO
Optimal
Câu trả lời đúng
NRU
Second Chance
Hệ điều hành sử dụng FAT32 để quản lí các file trên đĩa. Nếu kích thước
block là 4KB. Hỏi dung lượng của đĩa có thể lên đến bao nhiêu?
4TB
16TB
32TB
8TB
Câu trả lời đúng
16TB


---

## Slide 13: 9/6/25, 5:01 PM


![Hình ảnh Slide 13](./NLHĐH - Cuối kì (Google form)_images/slide_13_img_1.png)

NLHĐH - Cuối kì
Giả sử giải pháp để giải quyết vấn đề mutual-exclusion cho 2 tiến trình P0
và P1 có mức ưu tiên như nhau được mô tả như Hình. Tiến trình P0 vào CS
khi turn = 0 và tiến trình P1 vào CS khi turn = 1. Tiến trình nào sẽ vào CS
trước?
P1
Cả P0 và P1 đều vào CS
P0 và P1 chờ mãi mãi bên ngoài CS
P0


---

## Slide 14: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Các yêu cầu truy xuất được gửi đến hàng đợi của đĩa theo thứ tự: 214, 154,
49, 126, 4, 23, và 70. Giả sử rằng đầu từ đang xuất phát ở cylinder 50. Tính
tổng cộng đầu từ di chuyển qua bao nhiêu cylinder nếu sử dụng thuật toán
SSF?
300
Tất cả đều sai
320
310
Câu trả lời đúng
Tất cả đều sai
Một máy tính cung cấp 65536 khung trang và kích thước của mỗi khung
trang là 4096 bytes, địa chỉ vật lý sẽ là bao nhiêu bits?
28 bits
25 bits
26 bits
27 bits


---

## Slide 15: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Phát biểu nào sau đây về thiết bị character là đúng?
Lưu giữ thông tin theo dãy các ký tự liên tiếp
Các thao tác trên thiết bị character là put,get
Lưu giữ trông tin theo dãy các ký tự liên tiếp
Tất cả đều đúng
Câu trả lời đúng
Tất cả đều đúng
Một đĩa cứng HDD vật lý của máy IBM PC có 65536 cylinders, 16 heads, 63
sectors/ 1 track, và 512 bytes/ 1 sector. Kích thước của đĩa là bao nhiêu
31.5 GB
33.5 GB
63 GB
67 GB


---

## Slide 16: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Cho biết địa chỉ vật lý (Cylinder 15, Head 0, Sector 5) tương ứng với sector
vật lý nào trên đĩa mềm IBM 1.44MB chuẩn? Biết rằng đĩa này có 18
sectors/ 1 track và 80 cylinders trên toàn bộ đĩa
295
294
293
292
Câu trả lời đúng
293
Các yêu cầu truy xuất được gửi đến hàng đợi của đĩa theo thứ tự: 151, 47,
126, 4, 111, 23, 500, và 76. Giả sử rằng đầu từ đang xuất phát ở cylinder 50
và hướng di chuyển đang UP. Thứ tự thực hiện sẽ như thế nào nếu sử dụng
thuật toán Elevator?
50, 47, 23, 4, 76, 111, 126, 151, 500
50, 47, 76, 23, 4, 111, 126, 151, 500
50, 47, 23, 76, 111, 126, 151, 4, 500
50, 76, 111, 126, 151, 500, 47, 23, 4
Câu trả lời đúng
50, 76, 111, 126, 151, 500, 47, 23, 4


---

## Slide 17: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
ISR - Interrupt Service Routine là một tiến trình dịch vụ ngắt được khởi tạo
bởi ngắt phần cứng, lệnh ngắt phần mềm hoặc ngoại lệ và được sử dụng
để triển khai trình điều khiển thiết bị (device drivers) hoặc chuyển đổi giữa
các chế độ hoạt động được bảo vệ như lời gọi hệ thống(system calls). CPU
thường thực thi tiến trình dịch vụ ngắt _______
bằng cách kiểm tra thanh ghi ngắt ở cuối chu kỳ tìm nạp
ngay khi một ngắt được đưa ra (raise)
bằng cách kiểm tra thanh ghi ngắt sau khi kết thúc việc thực hiện câu lệnh hiện tại
bằng cách kiểm tra thanh ghi ngắt tại các khoảng thời gian cố định
Câu trả lời đúng
bằng cách kiểm tra thanh ghi ngắt sau khi kết thúc việc thực hiện câu lệnh hiện tại
Sau khi đĩa cứng được sản xuất, trước khi đưa vào sử dụng đĩa cứng cần
phải được thực hiện theo thứ tự các bước nào sau đây?
1. Đĩa cứng được phân vùng
2. Mỗi tấm đĩa(platter) phải được thực hiện lệnh format ở mức thấp bởi
phần mềm
3. Thực hiện format mức cao cho mỗi partition
3,2,1
1,2,3
2,1,3
2,3,1
Câu trả lời đúng
2,1,3


---

## Slide 18: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Kích thước của một đơn vị cấp phát (allocation unit) được thiết kế cực kỳ
quan trọng trong quản lý bộ nhớ. Nếu một đơn vị cấp phát là 4 bytes, bộ
nhớ 32n bits thì sẽ sử dụng n bits của Bitmap. Vì thế Bitmap sẽ cần _____
bộ nhớ
n
8
Câu trả lời đúng
Khi sử dụng kỹ thuật bộ nhớ ảo nếu tăng dung lượng Ram cho máy tính
thường cải thiện hiệu suất của chương trình vì ______
ít xảy ra lỗi phân đoạn (segmentation fault) hơn
ít xảy ra lỗi trang (page fault) hơn
RAM có dung lượng lớn hơn sẽ cho tốc độ nhanh hơn
bộ nhớ ảo tăng
Câu trả lời đúng
ít xảy ra lỗi trang (page fault) hơn


---

## Slide 19: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Một máy tính cung cấp 4 khung trang (0-3) cho mỗi chương trình. Lần lượt
các khung trang được truy cập theo thứ tự : 0 2 1 3 2 0 1 3 thì lỗi trang xảy
ra. Vậy khung trang nào sẽ được thay thế nếu sử dụng thuật toán LRU.
Khung trang 3
Khung trang 0
Khung trang 1
Khung trang 2
Câu trả lời đúng
Khung trang 2
Lớp nào trong 4 lớp của phần mềm vào/ ra thực hiện "Kiểm tra user có
được phép sử dụng thiết bị?
Phần mềm ở mức người dùng
Phần mềm độc lập với thiết bị
Điều khiển ngắt
Driver của thiết bị
Câu trả lời đúng
Phần mềm độc lập với thiết bị


---

## Slide 20: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Process Control Block (PCB) không chứa __________
Bootstrap program
Data
Code
Stack
Một máy tính với 32 bits địa chỉ ảo (virtual address) sử dụng bảng trang 2
mức. Địa chỉ ảo sẽ được chia thành 9 bits cho mức 1 và 10 bits cho mức 2,
và còn lại cho offset. Vậy kích thước của 1 trang sẽ là bao nhiêu ?
4 KB
16 KB
2 KB
8 KB
Câu trả lời đúng
8 KB
Bộ điều khiển của đĩa mềm sử dụng lệnh RECALIBRATE để
Kiểm tra lỗi
Di chuyển cánh tay trỏ ra xa và thiết lập lại cylinder về 0
Câu trả lời đúng
Di chuyển cánh tay trỏ ra xa và thiết lập lại cylinder về 0


---

## Slide 21: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Lớp driver của phần mềm vào/ ra thực hiện các chức năng:
Thiết lập các thanh ghi, kiểm tra trạng thái của thiết bị, kiểm tra kết quả.
Tất cả đều đúng
Thực hiện các lời gọi vào/ ra
Định khối, định bộ đệm, đặt tên, bảo vệ
_______ yêu cầu trình điều khiển các thiết bị (device driver) như một bộ dịch
chuyển (translator) giữa thiết bị phần cứng và các ứng dụng hoặc hệ điều
hành sử dụng nó.
RAM
Disk
Register
Cache
Câu trả lời đúng
Disk


---

## Slide 22: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Lệnh format mức cao trên mỗi partition của đĩa, nhằm mục đích __________
Định dạng dãy các track, số sector trên mỗi track
đặt boot block, phần quản trị không gian free, root directory, và hệ thống file lên
partition đó
định dạng số Cyclinder và số sector
đọc boot sector từ partition này và chạy nó
Câu trả lời đúng
đặt boot block, phần quản trị không gian free, root directory, và hệ thống file lên
partition đó
Phát biểu nào về data segment là đúng?
Data segment không thể swap ra đĩa
Data segment không thể tăng kích thước
Data segment đơn thuần chỉ là read-only
Data segment là nơi chứa tất cả các biến, string, array, và các dữ liệu khác của
chương trình
Câu trả lời đúng
Data segment là nơi chứa tất cả các biến, string, array, và các dữ liệu khác của
chương trình


---

## Slide 23: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Trong Bash, sử dụng câu lệnh nào sau đây để xoá thư mục tên "Operating
System"?
rm Operating System
rm -r Operating System
rm - r Operating\ System
rm Operating\ System
Câu trả lời đúng
rm - r Operating\ System
Sector 0 của đĩa cứng được gọi là ______. Nó dùng để boot máy tính
Free block
Master Boot Record
Super block
Boot block
Câu trả lời đúng
Master Boot Record


---

## Slide 24: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Sau khi phân vùng đĩa được định dạng lần đầu tiên, bitmap sẽ như sau :
1000 0000 0000 0000 0000 (block đầu tiên được dùng cho root directory).
Hệ thống file sử dụng kỹ thuật cấp phát liên tục và luôn luôn tìm block xuất
phát free có số nhỏ nhất, sau đó lần lượt: Ghi file A - kích thước 6 block; ghi
file B - kích thước 5 block; Xoá file A; Ghi file C - kích thước 8 block; Xoá file
B. Hỏi bitmap bây giờ có nội dung?
1000 0000 0000 1111 1111
1111 1110 0000 1100 0000
1111 1100 0000 1111 1111
1111 1110 0000 1111 1111
Giả sử không gian địa chỉ ảo 2^32 byte, kích thước trang là 4KB và sử dụng
bảng trang 2 mức (10 bits cho mức 1 và 10 bits cho mức 2). Nếu địa chỉ ảo
là Ox00804005 ở hệ 16, thì giá trị PT1, PT2, offset là bao nhiêu trong hệ 10
PT1 = 2, PT2 = 4; offset = 5
PT1 = 10, PT2 = 8; offset = 5
PT1 = 2, PT2 = 8; offset = 5
PT1 = 10, PT2 = 4; offset = 5


---

## Slide 25: 9/6/25, 5:01 PM


![Hình ảnh Slide 25](./NLHĐH - Cuối kì (Google form)_images/slide_25_img_1.png)

NLHĐH - Cuối kì
Giả sử TLB (Translation Lookaside Buffer) được cho như bảng sau. Điều gì
sẽ xảy ra nếu CPU cố gắng thực hiện lệnh write lên trang ảo thứ 25?
Khung trang thứ 45 sẽ được chỉnh sửa.
Khung trang thứ 45 sẽ được tham chiếu
Lỗi trang xảy ra
Lệnh bảo vệ trang sinh ra
Câu trả lời đúng
Lệnh bảo vệ trang sinh ra


---

## Slide 26: 9/6/25, 5:01 PM


![Hình ảnh Slide 26](./NLHĐH - Cuối kì (Google form)_images/slide_26_img_1.png)

NLHĐH - Cuối kì
Giả sử một máy tính với 16 bits địa chỉ ảo sử dụng bảng trang một mức và
15 bits địa chỉ vật lý. Nội dung bảng trang được cho như hình. Địa chỉ vật lý
ra sẽ được MMU ánh xạ là bao nhiêu với địa chỉ ảo vào là 1001 0000 0000
0100?
110 0000 0000 0100
Lỗi trang
011 0000 0000 0100
001 0000 0000 0100
Câu trả lời đúng
Lỗi trang


---

## Slide 27: 9/6/25, 5:01 PM

NLHĐH - Cuối kì
Bit Modified (M) được thiết kế trong Bảng trang nhằm mục đích _________
làm giảm thời gian thay thế trang khi lỗi trang xảy ra
cấp phát động bộ nhớ
thực thi thuật toán thay thế trang FIFO
đánh dấu trang khi có bất kỳ thao tác tham chiếu đến trang
Nội dung này không phải do Google tạo ra hay xác nhận. - Liên hệ với chủ sở hữu biểu mẫu - Điều khoản Dịch vụ -
Chính sách quyền riêng tư
Biểu mẫu này có vẻ đáng ngờ không? Báo cáo
Biểu mẫu


---

## Slide 28: 9/6/25, 5:01 PM

NLHĐH - Cuối kì

