d![image](images/DaCoDA_image26.png)

![image](images/DaCoDA_image4.png)

![image](images/DaCoDA_image31.png)

0x -> 16 , 1 bit -> 4 bit nhị phân

![image](images/DaCoDA_image14.png)

Dung lượng bộ nhớ  : 4096 * 4096B = 2^24 Byte -> Đánh địa chỉ theo Byte -> Cần 24 bit địa chỉ

![image](images/DaCoDA_image20.png)

Elevator = SCAN : Đi tới 2 biên gặp thằng nào phục vụ thằng đó

C-SCAN : Đi tới biên đầu tiên , lần về biên thứ 2 k phục vụ bất cứ thằng nào

FCFS : Theo thứ tự của đề bài

![image](images/DaCoDA_image32.png)

Các bit này nằm trong phần thuật toán thay thế trang

![image](images/DaCoDA_image17.png)

Nằm trong phần giới thiệu về HDD

Nếu thời gian để disk đưa vào đúng sector thì là độ trễ quay

![image](images/DaCoDA_image3.png)

Còn 13 bit cho OFFSET , -> có 2^13 mà mỗi địa chỉ 1byte -> 2^13 byte = 2^3 * 2^10 byte = 8 KB

![image](images/DaCoDA_image18.png)

ưu tiên thay thế  R M : 0 0 -> 0 1 ->  -> 1 1

![image](images/DaCoDA_image11.png)

![image](images/DaCoDA_image9.png)

Lúc format , sẽ tìm ra các sector bị lỗi và thay thế nó bằng sector dự phòng mà các sector dự phòng này lại không được tính vào dung lượng định dạng -> Thiếu hụt dung lượng của các sector bad đó

![image](images/DaCoDA_image1.png)

Text segment là nơi lưu code và có kích thước cố định

![image](images/DaCoDA_image28.png)

![image](images/DaCoDA_image24.png)

Nhân hết lại -> 2 ^ 36 -> 64 GB

![image](images/DaCoDA_image27.png)

First - fit ( tìm vùng nhớ đủ rộng đầu tiên )  , best fit ( tìm vùng nhớ nhỏ nhất đủ rộng ) bị phân mảnh ngoài

Paging -> Phân mảnh trong

![image](images/DaCoDA_image22.png)

![image](images/DaCoDA_image6.png)

Dung lượng bộ nhớ -> 2^48 byte -> So trang = 2^48 byte / 2 ^ 23  byte = 2^ 35

![image](images/DaCoDA_image19.png)

First - fit : Tìm vùng nhớ đầu tiên đủ sức chứa

Best - fit : Tìm vùng nhớ nhỏ nhất đủ sức chứa

Worst - fit : Tìm vùng nhớ lớn nhất đủ sức chứa

Thử cả 3 thì chỉ có Best Fit là nạp được toàn bộ tiến trình

![image](images/DaCoDA_image2.png)

![image](images/DaCoDA_image16.png)

Aging khá giống với Approxiamate LRU

![image](images/DaCoDA_image13.png)

Thiết bị character không có bất cứ thao tác tìm kiếm nào

![image](images/DaCoDA_image25.png)![image](images/DaCoDA_image33.png)![image](images/DaCoDA_image8.png)

Phân mảnh ngoài : Tổng kích thước các ô nhớ nhỏ đủ cho 1 tiến trình nhưng k thể chứa tiến trình

Có 2 pp -> nén toàn bộ (tốn kém )  và paging ( bị phân mảnh trong )

![image](images/DaCoDA_image35.png)

![image](images/DaCoDA_image29.png)

![image](images/DaCoDA_image12.png)

![image](images/DaCoDA_image7.png)

Có 16 page ảo ( page logic ) → 4 bit đầu để biết đang nằm ở page size nào

1001 → 9 , được ánh xạ vào frame vật lý 000 , nhưng trang  chưa được lưu trong bộ nhớ vật lý (P/A = 0)→ Lỗi trang

Nếu giả sử P/A =1

thì địa chỉ vật lý tương ứng sẽ thay 4 bit của page logic thành 3 bit tương ứng trong bảng của page frame

→ 000 0000 0000 0100

![image](images/DaCoDA_image21.png)

Trang ảo 25 với page frame number tương ứng là 45 và đã được lưu trong bộ nhớ ( VALID = 1) chỉ có quyền R/X ( Đọc và thực thi ) do đó khi cố gắng thực hiện lệnh write thì sẽ sinh ra lệnh bảo vệ Nếu valid = 0 → Lỗi trang

Nếu Protection là RW thì Page Frame number 45 sẽ được sửa đổi → D

![image](images/DaCoDA_image5.png)

![image](images/DaCoDA_image30.png)![image](images/DaCoDA_image23.png)![image](images/DaCoDA_image15.png)![image](images/DaCoDA_image10.png)

![image](images/DaCoDA_image34.png)
