# Trang con cho từng gói dịch vụ (chạy bằng exec trong build.py, sau 4 trang lĩnh vực).
# Gói lấy đúng từ các nhóm việc/chương trình đã liệt kê ở 4 trang lĩnh vực (SUBNAV trong partials.py).
# Không bịa số liệu, khách hàng, dự án. Trang dịch vụ giữ định vị doanh nghiệp vừa và nhỏ (SME).

POST_BY_SLUG = {p["slug"]: p for p in PUBLIC_POSTS}

# Tài liệu ở trang Tài nguyên (khóa → tên) để trang con gợi ý; nội dung tài liệu ở trang_moi.py
DOC_NAMES = {
 "checklist-he-thong-nhan-su": "Checklist tự đánh giá hệ thống quản trị nhân sự",
 "mau-mo-ta-cong-viec": "Mẫu mô tả công việc gắn KPI và năng lực",
 "checklist-trien-khai-luong-3p": "Checklist chuẩn bị triển khai lương 3P",
 "bang-cham-diem-bai-toan-ai": "Bảng chấm điểm chọn bài toán AI đầu tiên",
}

SUBS = {}
# ---------------------------------------------------------------- TƯ VẤN QUẢN TRỊ
SUBS[("tvqt", "chien-luoc-ke-hoach-nam")] = dict(
 title="Tư vấn chiến lược và kế hoạch kinh doanh năm (AOP) | BGM",
 desc="BGM cùng Ban điều hành xác định mục tiêu, chọn ưu tiên và lập kế hoạch kinh doanh năm (AOP) có ngân sách, người chịu trách nhiệm và nhịp theo dõi.",
 h1="Chiến~lược và kế~hoạch kinh~doanh năm (AOP)",
 lead="Định hướng của chủ doanh nghiệp chỉ tạo ra kết quả khi được chuyển thành mục tiêu cụ thể, kế hoạch hành động và ngân sách mà từng bộ phận hiểu và cam kết. BGM cùng Ban điều hành làm việc đó theo nguồn lực thực tế của doanh nghiệp.",
 vd_h2="Khi kế~hoạch năm chưa dẫn tới kết~quả",
 van_de=["Chiến lược nằm trong suy nghĩ của chủ doanh nghiệp, mỗi quản lý hiểu một kiểu.",
         "Kế hoạch năm chủ yếu là chỉ tiêu doanh thu, thiếu kế hoạch hành động và nguồn lực đi kèm.",
         "Ngân sách lập tách rời với mục tiêu, giữa năm phải xin bổ sung liên tục.",
         "Quá nhiều ưu tiên cùng lúc, nguồn lực bị dàn mỏng và không việc nào làm đến nơi.",
         "Kế hoạch lập xong vào đầu năm nhưng thiếu nhịp rà soát, cuối năm mới biết đã lệch."],
 fit="Dành cho chủ doanh nghiệp, CEO và Ban điều hành chuẩn bị kế hoạch năm, hoặc cần điều chỉnh hướng đi giữa kỳ.",
 how=[("Bắt đầu từ mô hình kinh doanh", "Phân tích doanh thu, lợi nhuận đến từ đâu và yếu tố nào đang cản trở, trước khi đặt mục tiêu."),
      ("Ít ưu tiên, đủ nguồn lực", "Chọn số ít mục tiêu trọng tâm cho năm. Mỗi mục tiêu có người chịu trách nhiệm, ngân sách và mốc kiểm tra."),
      ("Ban điều hành cùng xây dựng", "Kế hoạch được thống nhất qua các buổi làm việc với Ban điều hành và quản lý chủ chốt, để người thực hiện hiểu và cam kết.")],
 os=(["G1"], "Gói này thuộc công cụ <strong>G1 · Chiến lược &amp; kế hoạch năm</strong>, trụ Chiến lược &amp; Mục tiêu. Kế hoạch năm là đầu vào cho G2 (hệ thống mục tiêu BSC/KPI, OKR)."),
 out=["Báo cáo đánh giá hiện trạng kinh doanh và quản trị", "Định hướng chiến lược và mục tiêu trọng tâm của năm", "Kế hoạch hành động theo từng mảng, có người chịu trách nhiệm",
      "Ngân sách gắn với mục tiêu và kế hoạch", "Lịch rà soát định kỳ và mẫu báo cáo tiến độ"],
 steps=[("Khảo sát và đánh giá", "Thu thập số liệu kinh doanh, phỏng vấn Ban điều hành và quản lý chủ chốt, xác định điểm mạnh và điểm nghẽn."),
        ("Thống nhất định hướng", "Làm việc với Ban điều hành để chọn mục tiêu trọng tâm và phương án đạt mục tiêu."),
        ("Lập kế hoạch và ngân sách", "Chuyển mục tiêu thành kế hoạch hành động, nguồn lực và ngân sách cho từng bộ phận."),
        ("Thiết lập nhịp theo dõi", "Thống nhất lịch họp rà soát, mẫu báo cáo và cách điều chỉnh khi kết quả lệch kế hoạch.")],
 faqs=[("Nên lập kế hoạch năm vào thời điểm nào?", "Thường vào quý cuối của năm trước để kịp phân bổ mục tiêu và ngân sách. Doanh nghiệp cũng có thể điều chỉnh kế hoạch giữa năm khi thị trường hoặc nguồn lực thay đổi lớn."),
       ("AOP khác gì bản kế hoạch doanh thu?", "Kế hoạch doanh thu chỉ nêu con số cần đạt. AOP (kế hoạch hoạt động năm) nêu thêm cách đạt: chương trình hành động, người chịu trách nhiệm, nguồn lực, ngân sách và mốc kiểm tra."),
       ("Doanh nghiệp nhỏ có cần làm AOP không?", "Có, ở mức vừa sức. Với doanh nghiệp nhỏ, AOP có thể chỉ gồm vài mục tiêu trọng tâm và một bảng kế hoạch hành động, miễn là rõ ai làm gì, khi nào và cần bao nhiêu nguồn lực."),
       ("Sau khi có kế hoạch, BGM có hỗ trợ phân bổ KPI không?", "Có. Phân bổ mục tiêu xuống từng đơn vị thuộc gói Hệ thống mục tiêu BSC/KPI, OKR; 2 gói thường được làm nối tiếp nhau.")],
 posts=["tai-cau-truc-to-chuc-khi-nao-va-lam-the-nao", "dau-hieu-can-chuan-hoa-he-thong-nhan-su"], docs=["checklist-he-thong-nhan-su"],
 cta_h="Bắt~đầu kế~hoạch năm bằng một buổi trao~đổi", cta_sub="Anh/chị cho biết định hướng và những trở ngại đang gặp. BGM sẽ trao đổi để xác định phạm vi phù hợp với nguồn lực.")

SUBS[("tvqt", "bsc-kpi-okr")] = dict(
 title="Tư vấn xây dựng hệ thống BSC/KPI, OKR cho doanh nghiệp | BGM",
 desc="BGM thiết kế hệ thống mục tiêu BSC/KPI hoặc OKR: phân bổ mục tiêu từ cấp doanh nghiệp xuống từng đơn vị, chọn chỉ số đo được và nhịp theo dõi gắn với điều hành.",
 h1="Hệ~thống mục~tiêu BSC/KPI, OKR",
 lead="KPI chỉ có giá trị khi được dùng trong điều hành: giao việc, theo dõi, phản hồi và ra quyết định. BGM thiết kế hệ thống mục tiêu từ chiến lược của doanh nghiệp, chọn BSC/KPI hay OKR theo cách doanh nghiệp đang vận hành.",
 vd_h2="Khi KPI chưa được dùng trong điều~hành",
 van_de=["Hệ thống chỉ tiêu nhiều nhưng không rõ chỉ tiêu nào quan trọng nhất.",
         "KPI của từng phòng không liên kết với mục tiêu chung của doanh nghiệp.",
         "Số liệu để chấm KPI thiếu hoặc phải tổng hợp thủ công, cuối kỳ mới có.",
         "Đánh giá cuối kỳ còn hình thức, kết quả gần như ai cũng đạt.",
         "Lương thưởng chưa gắn với kết quả nên KPI không tạo động lực."],
 fit="Dành cho Ban điều hành, HRD và quản lý các khối khi xây mới hoặc làm lại hệ thống chỉ tiêu.",
 how=[("Từ chiến lược xuống chỉ số", "Mục tiêu cấp doanh nghiệp được phân bổ xuống khối, phòng và vị trí, để mỗi chỉ số trả lời được câu hỏi: nó đóng góp vào mục tiêu nào."),
      ("Chọn mô hình theo cách vận hành", "BSC/KPI hợp với nhu cầu đo ổn định, gắn với đánh giá và đãi ngộ. OKR hợp với mục tiêu đột phá, cần linh hoạt theo quý. Có thể kết hợp cả hai."),
      ("Đo được bằng dữ liệu sẵn có", "Mỗi chỉ số có định nghĩa, công thức, nguồn số liệu và người cập nhật. Chỉ số chưa có nguồn đo thì thay hoặc bổ sung cách thu thập.")],
 os=(["G2"], "Gói này thuộc công cụ <strong>G2 · Hệ thống mục tiêu</strong>, trụ Chiến lược &amp; Mục tiêu. Kết quả KPI là căn cứ cho đánh giá hiệu suất và lương thưởng (G5)."),
 out=["Bản đồ chiến lược và mục tiêu cấp doanh nghiệp", "Bộ chỉ số theo khối, phòng ban và vị trí chủ chốt", "Từ điển KPI: định nghĩa, công thức, nguồn số liệu, tần suất",
      "Quy chế giao, theo dõi và đánh giá KPI hoặc OKR", "Biểu mẫu báo cáo và lịch họp rà soát"],
 steps=[("Rà soát hiện trạng", "Đánh giá hệ thống chỉ tiêu, dữ liệu và cách đánh giá đang dùng; xác định chỉ số nên giữ, bỏ hoặc sửa."),
        ("Thiết kế mục tiêu cấp doanh nghiệp", "Cùng Ban điều hành chọn mục tiêu và chỉ số trọng tâm từ chiến lược, kế hoạch năm."),
        ("Phân bổ xuống đơn vị và vị trí", "Làm việc với từng phòng ban để thống nhất chỉ số, chỉ tiêu và nguồn đo."),
        ("Ban hành và vận hành thử", "Hoàn thiện quy chế, hướng dẫn quản lý cách giao và theo dõi; điều chỉnh sau kỳ đánh giá đầu tiên.")],
 faqs=[("Nên chọn BSC/KPI hay OKR?", "Tùy mục đích. Nếu cần hệ thống đo ổn định làm căn cứ đánh giá và trả thưởng, BSC/KPI thường phù hợp hơn. Nếu muốn đội ngũ theo đuổi mục tiêu đột phá trong từng quý, OKR phù hợp hơn và thường không gắn trực tiếp với lương. Nhiều doanh nghiệp dùng cả 2 cho 2 mục đích khác nhau."),
       ("Mỗi vị trí nên có bao nhiêu KPI?", "Không có con số chung. Nguyên tắc là đủ ít để người thực hiện nhớ và tập trung, đủ bao quát để không bỏ sót phần việc quan trọng. Số lượng cụ thể được thống nhất khi thiết kế cho từng nhóm vị trí."),
       ("Bộ phận hỗ trợ như hành chính, kế toán có đo bằng KPI được không?", "Được. Chỉ số của bộ phận hỗ trợ thường đo chất lượng, thời hạn và mức đáp ứng cho các bộ phận khác, thay vì doanh số."),
       ("Có cần phần mềm để vận hành KPI không?", "Không bắt buộc. Doanh nghiệp có thể bắt đầu bằng bảng tính và biểu mẫu chuẩn; phần mềm hoặc dashboard nên tính đến khi cách làm đã ổn định.")],
 posts=["luong-3p-bat-dau-tu-dau", "dau-hieu-can-chuan-hoa-he-thong-nhan-su"], docs=["mau-mo-ta-cong-viec"],
 cta_h="Trao~đổi về hệ~thống mục~tiêu", cta_sub="Anh/chị mô tả cách doanh nghiệp đang giao và đánh giá chỉ tiêu. BGM sẽ trao đổi để xác định nên làm lại từ đâu.")

SUBS[("tvqt", "co-cau-to-chuc-phan-quyen")] = dict(
 title="Tư vấn cơ cấu tổ chức, tái cấu trúc và phân quyền | BGM",
 desc="BGM thiết kế mới hoặc tái cấu trúc cơ cấu tổ chức: sơ đồ tổ chức, chức năng nhiệm vụ, ma trận trách nhiệm RACI, phân cấp phê duyệt DOA và cơ chế ra quyết định.",
 h1="Cơ~cấu tổ~chức, tái~cấu~trúc và phân~quyền",
 lead="Khi doanh nghiệp mở thêm chi nhánh, ngành hàng hoặc tăng nhanh nhân sự, cơ cấu cũ thường không còn theo kịp. BGM thiết kế lại bộ máy để mỗi bộ phận rõ việc, rõ trách nhiệm và quyết định được đưa ra đúng cấp.",
 vd_h2="Khi bộ~máy không còn theo~kịp quy~mô",
 van_de=["Sơ đồ tổ chức trên giấy khác với cách bộ máy vận hành thực tế.",
         "Có việc 2 phòng cùng làm, có việc không phòng nào nhận.",
         "Phần lớn quyết định, kể cả việc nhỏ, phải chờ chủ doanh nghiệp duyệt.",
         "Một người kiêm nhiều vai trò; khi người đó nghỉ, công việc bị gián đoạn.",
         "Mở chi nhánh hoặc ngành hàng mới nhưng chưa rõ quan hệ giữa các khối, đơn vị và văn phòng chính."],
 fit="Dành cho doanh nghiệp đang tăng trưởng, chuẩn bị mở rộng, hoặc cần tái cấu trúc để bộ máy gọn và rõ trách nhiệm hơn.",
 how=[("Cơ cấu đi theo chiến lược", "Bộ máy được thiết kế từ mô hình kinh doanh và kế hoạch phát triển, không sao chép sơ đồ của doanh nghiệp khác."),
      ("Rõ trách nhiệm đến từng đầu việc", "Chức năng nhiệm vụ được viết đến từng bộ phận; việc liên quan nhiều bên được phân vai bằng ma trận RACI."),
      ("Phân quyền đi kèm kiểm soát", "Phân cấp phê duyệt (DOA) xác định ai quyết định việc gì, đến hạn mức nào, kèm cơ chế báo cáo và kiểm soát sau phân quyền.")],
 os=(["G3", "G4"], "Gói này gồm 2 công cụ <strong>G3 · Cơ cấu &amp; chức năng nhiệm vụ</strong> và <strong>G4 · Phân quyền &amp; ra quyết định</strong>, trụ Tổ chức &amp; Phân quyền."),
 out=["Báo cáo chẩn đoán cơ cấu hiện tại", "Phương án cơ cấu (thiết kế mới hoặc tái cấu trúc) và sơ đồ tổ chức", "Chức năng, nhiệm vụ của từng bộ phận",
      "Ma trận trách nhiệm RACI cho các quy trình chính", "Ma trận phân cấp phê duyệt (DOA)", "Kế hoạch chuyển đổi và truyền thông thay đổi"],
 steps=[("Chẩn đoán", "Phỏng vấn các cấp, đối chiếu sơ đồ với cách làm việc thực tế, xác định điểm chồng chéo và khoảng trống."),
        ("Thiết kế phương án", "Đề xuất phương án cơ cấu, so sánh ưu nhược điểm và chi phí chuyển đổi để Ban điều hành chọn."),
        ("Chi tiết hóa", "Viết chức năng nhiệm vụ, RACI và DOA theo phương án đã chọn; thống nhất với từng bộ phận."),
        ("Chuyển đổi", "Lập lộ trình chuyển đổi, kế hoạch truyền thông với nhân sự và hỗ trợ giai đoạn đầu áp dụng.")],
 faqs=[("Khi nào nên tái cấu trúc thay vì điều chỉnh nhỏ?", "Khi vấn đề lặp lại ở nhiều bộ phận và bắt nguồn từ cách phân chia trách nhiệm, không phải từ một cá nhân. Bước chẩn đoán giúp xác định doanh nghiệp cần tái cấu trúc hay chỉ cần điều chỉnh một phần."),
       ("Tái cấu trúc có bắt buộc phải cắt giảm nhân sự không?", "Không. Mục tiêu là bộ máy rõ trách nhiệm và vận hành hiệu quả hơn. Việc bố trí lại nhân sự, nếu có, được cân nhắc cùng Ban điều hành và đi kèm kế hoạch truyền thông phù hợp."),
       ("RACI và DOA khác nhau thế nào?", "RACI xác định ai thực hiện, ai chịu trách nhiệm, ai được hỏi ý kiến và ai được thông báo trong một công việc. DOA xác định ai có quyền phê duyệt quyết định nào và đến hạn mức nào."),
       ("Sau khi có cơ cấu mới, cần làm gì tiếp?", "Thường là cập nhật mô tả công việc, KPI và khung năng lực cho các vị trí; với vị trí quản lý còn trống, doanh nghiệp có thể cần tuyển dụng.")],
 posts=["tai-cau-truc-to-chuc-khi-nao-va-lam-the-nao", "dau-hieu-can-chuan-hoa-he-thong-nhan-su"], docs=["mau-mo-ta-cong-viec", "checklist-he-thong-nhan-su"],
 cta_h="Trao~đổi về cơ~cấu và phân~quyền", cta_sub="Anh/chị cho biết doanh nghiệp đang thay đổi gì và vướng ở đâu. BGM sẽ trao đổi để xác định cần tái cấu trúc hay điều chỉnh một phần.")

SUBS[("tvqt", "luong-3p")] = dict(
 title="Tư vấn xây dựng hệ thống lương 3P và đánh giá hiệu suất | BGM",
 desc="BGM thiết kế hệ thống lương 3P cho doanh nghiệp: đánh giá giá trị công việc, thang bảng lương theo vị trí, năng lực và kết quả, gắn với đánh giá hiệu suất cá nhân.",
 h1="Hệ~thống lương~3P và đánh~giá hiệu~suất",
 lead="Lương 3P trả theo 3 yếu tố: vị trí công việc (P1), năng lực của người đảm nhận (P2) và kết quả đạt được (P3). BGM thiết kế hệ thống lương vừa với quỹ lương và dữ liệu hiện có, để doanh nghiệp giải thích được vì sao mỗi người nhận mức lương đó.",
 vd_h2="Khi cách trả lương khó giải~thích",
 van_de=["Lương quyết theo thỏa thuận từng người; cùng vị trí nhưng chênh lệch khó giải thích.",
         "Nhân sự giỏi đòi tăng lương hoặc nghỉ việc vì thấy chưa công bằng.",
         "Thưởng chia đều hoặc theo cảm tính, không gắn với kết quả công việc.",
         "Quỹ lương tăng hằng năm nhưng không rõ khoản tăng đó mang lại gì.",
         "Đánh giá hiệu suất chưa có tiêu chí rõ nên khó làm căn cứ trả lương."],
 fit="Dành cho chủ doanh nghiệp, HRD và kế toán trưởng khi xây mới hoặc làm lại chính sách lương thưởng.",
 how=[("Làm nền trước khi làm lương", "Lương 3P cần cơ cấu tổ chức, mô tả công việc và tiêu chí đánh giá rõ ràng. BGM rà soát các nền tảng này trước, thiếu đâu bổ sung đó."),
      ("Vừa với quỹ lương", "Thang bảng lương được tính trên quỹ lương hiện tại và khả năng chi trả, có phương án chuyển đổi để không ai bị giảm thu nhập đột ngột."),
      ("Giải thích được cho người lao động", "Mỗi mức lương có căn cứ: giá trị vị trí, bậc năng lực và kết quả đánh giá. Quản lý được hướng dẫn cách trao đổi với nhân viên.")],
 os=(["G5"], "Gói này thuộc công cụ <strong>G5 · Năng lực &amp; đãi ngộ</strong>, trụ Con người &amp; Lãnh đạo. Phần P3 dùng kết quả từ hệ thống mục tiêu (G2)."),
 out=["Đánh giá giá trị công việc và nhóm chức danh", "Thang bảng lương theo vị trí (P1)", "Cơ chế xếp bậc theo năng lực (P2)", "Cơ chế thưởng và trả theo kết quả (P3)",
      "Quy chế lương thưởng và quy trình đánh giá hiệu suất", "Phương án chuyển đổi và mô phỏng quỹ lương"],
 steps=[("Rà soát nền tảng", "Đánh giá cơ cấu, mô tả công việc, dữ liệu lương và cách đánh giá hiện tại; xác định phần cần bổ sung."),
        ("Đánh giá giá trị công việc", "Chấm điểm các vị trí theo tiêu chí thống nhất, xếp nhóm và xác định khung lương."),
        ("Thiết kế P2, P3 và mô phỏng", "Xây cơ chế năng lực, kết quả; mô phỏng trên quỹ lương thật để chọn phương án."),
        ("Ban hành và chuyển đổi", "Hoàn thiện quy chế, hướng dẫn quản lý, lập lộ trình chuyển đổi và truyền thông với người lao động.")],
 faqs=[("Doanh nghiệp nhỏ có làm lương 3P được không?", "Được, ở mức đơn giản. Doanh nghiệp ít vị trí có thể dùng ít bậc và ít tiêu chí hơn, miễn là nguyên tắc trả lương rõ ràng và nhất quán."),
       ("Chuyển sang lương 3P có làm giảm lương của ai không?", "Không nên. Phương án chuyển đổi thường giữ nguyên thu nhập hiện tại; phần chênh lệch được điều chỉnh dần qua các kỳ xét lương."),
       ("Cần chuẩn bị dữ liệu gì?", "Sơ đồ tổ chức, danh sách chức danh, bảng lương hiện tại và quy chế đang dùng. Dữ liệu lương chỉ trao đổi sau khi hai bên thống nhất phạm vi và cam kết bảo mật."),
       ("Có cần làm KPI trước khi làm lương 3P không?", "Phần P3 cần căn cứ đo kết quả. Nếu chưa có KPI, có thể làm song song hoặc dùng tiêu chí đánh giá đơn giản cho giai đoạn đầu.")],
 posts=["luong-3p-bat-dau-tu-dau", "dau-hieu-can-chuan-hoa-he-thong-nhan-su"], docs=["checklist-trien-khai-luong-3p", "mau-mo-ta-cong-viec"],
 cta_h="Trao~đổi về hệ~thống lương", cta_sub="Anh/chị mô tả cách doanh nghiệp đang trả lương và vấn đề gặp phải. Buổi đầu không cần gửi bảng lương hay dữ liệu nội bộ.")

SUBS[("tvqt", "khung-nang-luc")] = dict(
 title="Tư vấn khung năng lực, quản trị nhân tài và kế nhiệm | BGM",
 desc="BGM xây dựng khung năng lực cho các vị trí, tiêu chí nhận diện nhân tài, kế hoạch kế nhiệm và khung hệ thống đào tạo theo năng lực.",
 h1="Khung~năng~lực, nhân~tài và kế~nhiệm",
 lead="Khung năng lực trả lời câu hỏi: ở từng vị trí, doanh nghiệp cần người biết gì, làm được gì và hành xử thế nào. Từ đó, tuyển dụng, đánh giá, đào tạo và chọn người kế nhiệm có chung một căn cứ.",
 vd_h2="Khi con~người chưa có thước~đo chung",
 van_de=["Tuyển người chủ yếu dựa vào cảm nhận khi phỏng vấn.",
         "Chưa có tiêu chí để quyết định ai được đề bạt lên quản lý.",
         "Vị trí then chốt chỉ một người nắm việc, chưa ai sẵn sàng thay thế.",
         "Đào tạo theo phong trào, không rõ khóa học nào bù đắp năng lực nào.",
         "Nhân sự giỏi không thấy lộ trình phát triển nên tìm cơ hội ở nơi khác."],
 fit="Dành cho HRD, HRM và Ban điều hành khi cần căn cứ thống nhất cho tuyển dụng, đánh giá, đào tạo và đề bạt.",
 how=[("Ít năng lực, mô tả bằng hành vi", "Mỗi năng lực được mô tả bằng hành vi quan sát được theo từng cấp độ, để các quản lý đánh giá thống nhất."),
      ("Gắn với công việc thật", "Năng lực được rút ra từ chiến lược, giá trị cốt lõi và yêu cầu thực tế của từng nhóm vị trí."),
      ("Dùng cho nhiều việc", "Một khung năng lực dùng chung cho tuyển dụng, đánh giá, đào tạo, đề bạt và kế nhiệm.")],
 os=(["G5", "G6"], "Gói này thuộc công cụ <strong>G5 · Năng lực &amp; đãi ngộ</strong>; kết quả đánh giá năng lực là đầu vào cho phát triển quản lý và lãnh đạo (G6)."),
 out=["Từ điển năng lực: năng lực cốt lõi, quản lý, chuyên môn", "Khung năng lực theo nhóm vị trí và cấp độ", "Bộ công cụ đánh giá năng lực",
      "Tiêu chí nhận diện nhân tài và danh sách vị trí then chốt", "Kế hoạch kế nhiệm cho vị trí then chốt",
      "Khung hệ thống đào tạo theo năng lực: khảo sát nhu cầu, eLearning, đánh giá sau đào tạo"],
 steps=[("Chọn nhóm vị trí", "Chọn nhóm vị trí làm trước, thường là quản lý và vị trí then chốt; rà soát mô tả công việc."),
        ("Xây từ điển và khung", "Phỏng vấn, làm việc nhóm với quản lý để xác định năng lực và mức yêu cầu cho từng vị trí."),
        ("Đánh giá thử", "Áp dụng đánh giá trên nhóm nhỏ, hiệu chỉnh tiêu chí và cách chấm."),
        ("Ứng dụng", "Kết nối với tuyển dụng, đào tạo và kế nhiệm; hướng dẫn quản lý sử dụng.")],
 faqs=[("Có nên làm khung năng lực cho tất cả vị trí ngay từ đầu không?", "Không cần. Doanh nghiệp nên bắt đầu với nhóm quản lý hoặc vị trí then chốt, sau đó mở rộng dần."),
       ("Khung năng lực khác gì mô tả công việc?", "Mô tả công việc nêu nhiệm vụ và trách nhiệm của vị trí. Khung năng lực nêu kiến thức, kỹ năng và hành vi người đảm nhận cần có để hoàn thành các nhiệm vụ đó."),
       ("Kế hoạch kế nhiệm có nên công khai với nhân sự không?", "Tùy văn hóa doanh nghiệp. Nhiều nơi công khai lộ trình phát triển nhưng giữ kín danh sách kế nhiệm cụ thể. Cách làm phù hợp được thống nhất khi thiết kế.")],
 posts=["phat-trien-quan-ly-cap-trung", "dau-hieu-can-chuan-hoa-he-thong-nhan-su"], docs=["mau-mo-ta-cong-viec", "checklist-he-thong-nhan-su"],
 cta_h="Trao~đổi về khung năng~lực", cta_sub="Anh/chị cho biết nhóm vị trí cần làm trước và mục đích sử dụng. BGM sẽ đề xuất phạm vi vừa sức.")

SUBS[("tvqt", "quy-trinh-van-hanh")] = dict(
 title="Tư vấn chuẩn hóa quy trình và nâng cao hiệu quả vận hành | BGM",
 desc="BGM chuẩn hóa quy trình, phối hợp liên phòng ban, điểm bàn giao trong chuỗi giá trị, cơ chế kiểm soát và chỉ số vận hành để doanh nghiệp tự cải tiến.",
 h1="Quy~trình và hiệu~quả vận~hành",
 lead="Nhiều việc chậm không phải vì nhân viên làm kém, mà vì công việc bị kẹt ở chỗ bàn giao giữa các bộ phận. BGM xem xét cả chuỗi công việc, chuẩn hóa các quy trình chính và đặt chỉ số để doanh nghiệp tự cải tiến.",
 vd_h2="Khi công~việc kẹt giữa các bộ~phận",
 van_de=["Cùng một việc nhưng mỗi người làm một kiểu, kết quả phụ thuộc vào người làm.",
         "Công việc thường bị kẹt khi chuyển từ bộ phận này sang bộ phận khác.",
         "Khi có lỗi, khó xác định lỗi phát sinh ở bước nào và ai chịu trách nhiệm.",
         "Quy trình đã ban hành nhưng thực tế không ai làm theo.",
         "Lãnh đạo thiếu số liệu về thời gian xử lý và tỷ lệ lỗi của các khâu chính."],
 fit="Dành cho Ban điều hành và quản lý vận hành khi cần công việc chạy ổn định, ít phụ thuộc vào từng cá nhân.",
 how=[("Nhìn cả chuỗi giá trị", "Bắt đầu từ dòng chảy công việc, từ khi nhận yêu cầu đến khi giao cho khách hàng, rồi mới đi vào quy trình từng bộ phận."),
      ("Viết vừa đủ để làm theo", "Quy trình trình bày bằng lưu đồ, bảng phân vai và biểu mẫu ngắn gọn, đủ để người mới đọc và làm được."),
      ("Có chỉ số để cải tiến", "Mỗi quy trình chính có chỉ số vận hành như thời gian xử lý, tỷ lệ lỗi, để quản lý theo dõi và cải tiến.")],
 os=(["G8"], "Gói này thuộc công cụ <strong>G8 · Quy trình &amp; kiểm soát</strong>, trụ Quy trình &amp; Vận hành. Quy trình đã chuẩn hóa là điều kiện để ứng dụng AI và tự động hóa hiệu quả."),
 out=["Bản đồ chuỗi giá trị và danh mục quy trình", "Bộ quy trình chính: lưu đồ, phân vai, biểu mẫu", "Điểm bàn giao và cam kết giữa các bộ phận",
      "Cơ chế kiểm soát tại các điểm rủi ro", "Bộ chỉ số vận hành và mẫu báo cáo"],
 steps=[("Lập bản đồ hiện trạng", "Khảo sát cách công việc đang chạy qua các bộ phận, xác định điểm nghẽn và điểm rủi ro."),
        ("Chọn quy trình ưu tiên", "Chọn các quy trình ảnh hưởng lớn nhất đến khách hàng và kết quả kinh doanh để làm trước."),
        ("Thiết kế và thống nhất", "Viết quy trình mới cùng người thực hiện, thống nhất điểm bàn giao và chỉ số."),
        ("Áp dụng và cải tiến", "Hướng dẫn áp dụng, theo dõi chỉ số giai đoạn đầu và điều chỉnh.")],
 faqs=[("Nên chuẩn hóa quy trình nào trước?", "Những quy trình ảnh hưởng trực tiếp đến khách hàng, doanh thu hoặc dòng tiền, và những quy trình thường xảy ra lỗi hoặc chậm trễ."),
       ("Doanh nghiệp đã có ISO thì có cần làm lại không?", "Không nhất thiết. BGM rà soát hệ thống hiện có, giữ phần đang vận hành tốt và tập trung vào điểm bàn giao, phân vai và chỉ số còn thiếu."),
       ("Chuẩn hóa quy trình liên quan gì đến AI?", "Quy trình rõ ràng và dữ liệu được ghi nhận đúng chỗ là điều kiện để AI Agent và tự động hóa làm đúng việc. Khi quy trình còn rối, AI chỉ khiến sai sót lặp lại nhanh hơn.")],
 posts=["tai-cau-truc-to-chuc-khi-nao-va-lam-the-nao", "ung-dung-ai-trong-quan-tri-nhan-su"], docs=["bang-cham-diem-bai-toan-ai"],
 cta_h="Trao~đổi về quy~trình vận~hành", cta_sub="Anh/chị cho biết khâu nào đang chậm hoặc hay sai. BGM sẽ trao đổi để xác định quy trình nên làm trước.")

# ---------------------------------------------------------------- ĐÀO TẠO

# ---------------------------------------------------------------- TUYỂN DỤNG CẤP CAO
TD_OS = (["G7", "G3", "G5"], "Tuyển dụng nhân sự cấp cao là công cụ <strong>G7</strong>, thuộc trụ Con người &amp; Lãnh đạo. Vị trí cần tuyển được làm rõ cùng G3 (cơ cấu, chức năng nhiệm vụ) và G5 (năng lực, đãi ngộ).")
TD_FEE = ("BGM có thu phí ứng viên không?", "Không. Chi phí dịch vụ do doanh nghiệp chi trả theo hợp đồng.")
TD_COST = ("Chi phí được tính như thế nào?", "Theo vị trí và phạm vi tìm kiếm, ghi rõ trong hợp đồng.")
SUBS[("td", "quan-ly-cap-trung")] = dict(
 title="Tuyển dụng quản lý cấp trung: trưởng, phó phòng | BGM",
 desc="BGM tìm kiếm trưởng phòng, phó phòng, quản lý bộ phận: phân tích vị trí trước khi tìm người, đánh giá theo năng lực và hỗ trợ giai đoạn đầu nhận việc.",
 h1="Tuyển~dụng quản~lý cấp~trung",
 lead="Trưởng, phó phòng và quản lý bộ phận là người trực tiếp biến kế hoạch thành kết quả. BGM tìm kiếm ứng viên cho nhóm vị trí này bằng cách làm rõ vị trí trong tổ chức trước, rồi đánh giá ứng viên theo năng lực đã thống nhất.",
 vd_h2="Khi nào nên dùng dịch~vụ", vd_eyebrow="Khi nào nên dùng",
 van_de=["Đăng tuyển nhiều lần nhưng ứng viên chưa đủ kinh nghiệm quản lý.",
         "Mở chi nhánh, nhà máy hoặc phòng ban mới và cần người quản lý ngay từ đầu.",
         "Đề bạt nội bộ nhưng chưa có người sẵn sàng.",
         "Quản lý cũ nghỉ việc, bộ phận đang thiếu người dẫn dắt."],
 fit="Vị trí: trưởng, phó phòng, quản lý bộ phận ở các chức năng nhân sự, tài chính, kinh doanh, vận hành, công nghệ, pháp chế.",
 how=[("Làm rõ vị trí trước", "Thống nhất trách nhiệm, quyền hạn, chỉ số đánh giá và người báo cáo trực tiếp trước khi tìm ứng viên."),
      ("Đánh giá năng lực quản lý", "Ngoài chuyên môn, ứng viên được đánh giá về giao việc, dẫn dắt đội ngũ và phối hợp với bộ phận khác."),
      ("Hỗ trợ giai đoạn đầu", "Theo dõi giai đoạn đầu ứng viên nhận việc; khi cần, kết hợp chương trình Năng lực quản lý cấp trung.")],
 os=TD_OS,
 out=["Bản phân tích vị trí và chân dung ứng viên", "Mô tả công việc cập nhật (khi cần)", "Danh sách ngắn ứng viên kèm nhận xét đánh giá", "Hỗ trợ lịch phỏng vấn và trao đổi điều kiện"],
 steps=[("Phân tích vị trí", "Trao đổi bối cảnh, lý do tuyển; thống nhất trách nhiệm, chỉ số đánh giá, năng lực cần có và khung đãi ngộ."),
        ("Tìm kiếm và tiếp cận", "Tìm ứng viên phù hợp và tiếp cận một cách kín đáo."),
        ("Sàng lọc và đánh giá", "Phỏng vấn, đánh giá năng lực theo chân dung đã thống nhất."),
        ("Giới thiệu và hỗ trợ nhận việc", "Gửi hồ sơ kèm nhận xét (khi ứng viên đồng ý), phối hợp phỏng vấn và theo dõi giai đoạn đầu.")],
 faqs=[("BGM nhận tìm kiếm quản lý ở những chức năng nào?", "Nhân sự, tài chính – kế toán, kinh doanh và phát triển thị trường, vận hành – sản xuất – chất lượng, công nghệ và dữ liệu, pháp chế."),
       ("Doanh nghiệp có cần chuẩn bị sẵn mô tả công việc không?", "Không bắt buộc. Hai bên làm rõ vị trí ở bước đầu; nếu chưa có mô tả công việc, bản mô tả được thống nhất trước khi tìm kiếm."),
       ("Thời gian giới thiệu danh sách ứng viên là bao lâu?", "Tùy vị trí và thị trường nhân lực. BGM thống nhất mốc thời gian với doanh nghiệp sau bước phân tích vị trí."),
       TD_COST, TD_FEE],
 posts=["phat-trien-quan-ly-cap-trung"], docs=["mau-mo-ta-cong-viec"],
 cta_h="Gửi yêu~cầu tuyển quản~lý cấp~trung", cta_sub="Anh/chị mô tả vị trí và bối cảnh. BGM sẽ liên hệ để cùng phân tích vị trí trước khi tìm kiếm.", cta_btn="Gửi yêu cầu", variant="recruit")

SUBS[("td", "quan-ly-cap-cao")] = dict(
 title="Tuyển dụng quản lý cấp cao, giám đốc và Ban điều hành | BGM",
 desc="BGM tìm kiếm giám đốc khối, giám đốc chức năng, giám đốc chi nhánh và vị trí trong Ban giám đốc; nhận tuyển kín, bảo mật thông tin hai phía.",
 h1="Tuyển~dụng quản~lý cấp~cao và Ban~điều~hành",
 lead="Ở cấp giám đốc, người phù hợp cần khớp với chiến lược, cách điều hành của Ban lãnh đạo và văn hóa doanh nghiệp. BGM tìm kiếm kín đáo, đánh giá kỹ và giữ bảo mật thông tin cho cả doanh nghiệp lẫn ứng viên.",
 vd_h2="Khi nào nên dùng dịch~vụ", vd_eyebrow="Khi nào nên dùng",
 van_de=["Cần giám đốc khối hoặc giám đốc chức năng cho giai đoạn phát triển mới.",
         "Cần thay thế người đương nhiệm mà chưa thể công bố rộng rãi (tuyển kín).",
         "Vừa tái cấu trúc, có vị trí mới trên sơ đồ nhưng chưa rõ chân dung người phù hợp.",
         "Ban điều hành không đủ thời gian tự sàng lọc và đánh giá ứng viên qua nhiều vòng."],
 fit="Vị trí: giám đốc khối, giám đốc chức năng, giám đốc chi nhánh và các vị trí trong Ban giám đốc.",
 how=[("Hiểu chiến lược trước khi tìm người", "Vị trí được phân tích từ chiến lược, cơ cấu và kỳ vọng của Ban điều hành, không chỉ từ bản mô tả công việc."),
      ("Tuyển kín khi cần", "Thông tin vị trí chỉ chia sẻ với ứng viên ở mức cần thiết và theo thống nhất với doanh nghiệp."),
      ("Doanh nghiệp là người quyết định", "BGM giới thiệu ứng viên kèm nhận xét. Hồ sơ chỉ gửi cho doanh nghiệp khi ứng viên đồng ý, theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15.")],
 os=TD_OS,
 out=["Bản phân tích vị trí: trách nhiệm, quyền hạn, chỉ số đánh giá, khung đãi ngộ", "Chân dung ứng viên theo năng lực", "Danh sách ngắn ứng viên kèm nhận xét đánh giá",
      "Hỗ trợ phỏng vấn với Ban điều hành và trao đổi điều kiện", "Theo dõi giai đoạn đầu nhận việc"],
 steps=td_steps, steps_h2="6 bước tìm và giới~thiệu ứng~viên", steps_cls="steps--6",
 faqs=[("BGM có nhận tuyển kín để thay thế người đương nhiệm không?", "Có. Thông tin vị trí chỉ chia sẻ với ứng viên ở mức cần thiết và theo thống nhất với doanh nghiệp."),
       ("Khi vị trí mới chưa được mô tả rõ thì làm thế nào?", "Tư vấn quản trị hỗ trợ thiết kế cơ cấu, chức năng nhiệm vụ và khung năng lực trước khi tuyển, để chân dung ứng viên có căn cứ."),
       ("Thời gian giới thiệu danh sách ứng viên là bao lâu?", "Tùy vị trí và thị trường nhân lực. BGM thống nhất mốc thời gian với doanh nghiệp sau bước phân tích vị trí."),
       TD_COST, TD_FEE],
 posts=["tai-cau-truc-to-chuc-khi-nao-va-lam-the-nao"], docs=["mau-mo-ta-cong-viec"],
 cta_h="Gửi yêu~cầu tìm~kiếm nhân~sự cấp~cao", cta_sub="Anh/chị mô tả vị trí và bối cảnh. Thông tin vị trí được bảo mật, kể cả vị trí tuyển kín.", cta_btn="Gửi yêu cầu", variant="recruit")

# ---------------------------------------------------------------- GIẢI PHÁP AI
AI_OS = (["G9", "G10"], "Giải pháp AI gồm 2 công cụ thuộc trụ Dữ liệu &amp; AI: <strong>G9 · Báo cáo quản trị &amp; dữ liệu</strong> và <strong>G10 · AI Agent &amp; quản trị AI</strong>.")
AI_API = ("Chi phí nền tảng và API được tính như thế nào?", "Chi phí này được tách riêng với chi phí triển khai để doanh nghiệp theo dõi và tự kiểm soát.")
SUBS[("ai", "audit-lo-trinh-ai")] = dict(
 title="AI Business Audit và lộ trình ứng dụng AI cho SME | BGM",
 desc="BGM khảo sát hiện trạng, đánh giá mức sẵn sàng, tìm cơ hội ứng dụng AI, chọn bài toán ưu tiên và lập AI Business Roadmap khớp với chiến lược, nguồn lực.",
 h1="AI Business Audit và lộ~trình ứng~dụng AI",
 lead="Trước khi đầu tư công cụ, doanh nghiệp cần biết nên dùng AI cho việc gì, dữ liệu đã sẵn sàng chưa và ai chịu trách nhiệm. AI Business Audit trả lời các câu hỏi đó và chuyển thành lộ trình có thứ tự ưu tiên.",
 vd_h2="Khi chưa biết bắt~đầu AI từ đâu",
 van_de=prob_ai,
 fit="Dành cho chủ doanh nghiệp và Ban điều hành muốn đầu tư AI có kế hoạch, thay vì thử từng công cụ.",
 how=[("Bắt đầu từ chi phí đang phải trả", "Tìm những việc đang tốn nhiều thời gian, dễ sai hoặc làm chậm khách hàng, rồi mới xét AI có giúp được không."),
      ("Chấm điểm để chọn", "Mỗi cơ hội được đánh giá theo giá trị kỳ vọng, mức sẵn sàng của dữ liệu, độ phức tạp và rủi ro."),
      ("Lộ trình có điểm quyết định", "Lộ trình 30–90 ngày tùy điều kiện, có tiêu chí để quyết định mở rộng hay dừng sau thử nghiệm.")],
 os=AI_OS,
 out=["Báo cáo AI Business Audit", "Bản đồ cơ hội ứng dụng AI", "Danh sách bài toán (use case) ưu tiên", "AI Business Roadmap", "Dự kiến nguồn lực, chi phí và tiêu chí đánh giá"],
 steps=[("Khảo sát", "Tìm hiểu mục tiêu, quy trình, dữ liệu và công cụ hiện có; trao đổi với người phụ trách các nghiệp vụ."),
        ("Đánh giá mức sẵn sàng", "Đánh giá dữ liệu, quy trình, con người và quy định sử dụng AI của doanh nghiệp."),
        ("Chọn bài toán ưu tiên", "Lập bản đồ cơ hội, chấm điểm và cùng lãnh đạo chọn bài toán làm trước."),
        ("Lập lộ trình", "Đề xuất lộ trình, nguồn lực, chi phí dự kiến và tiêu chí đánh giá cho từng bước.")],
 faqs=[("Doanh nghiệp chưa có nhiều dữ liệu có làm được không?", "Bước AI Business Audit đánh giá dữ liệu, quy trình và công cụ đang có để chọn bài toán khả thi trước, sau đó mới lập lộ trình."),
       ("Audit thực hiện trong bao lâu?", "Tùy quy mô và số nghiệp vụ cần khảo sát. Thời gian và sản phẩm bàn giao được thống nhất trong hợp đồng."),
       ("Có cần gửi dữ liệu nội bộ khi trao đổi ban đầu không?", "Không. Buổi đầu chỉ cần mô tả bài toán và quy trình. Vui lòng không gửi dữ liệu nhạy cảm qua biểu mẫu hoặc email.")],
 posts=["ung-dung-ai-trong-quan-tri-nhan-su"], docs=["bang-cham-diem-bai-toan-ai"],
 cta_h="Chọn đúng bài~toán~AI đầu~tiên", cta_sub="Anh/chị mô tả công việc đang tốn nhiều thời gian hoặc mục tiêu muốn đạt. BGM sẽ trao đổi để xác định bài toán nên làm trước.")

SUBS[("ai", "ai-agent-tu-dong-hoa")] = dict(
 title="Thiết kế AI Agent và tự động hóa quy trình | BGM",
 desc="BGM thiết kế AI Agent theo chức năng, tự động hóa việc phù hợp và kết nối AI với phần mềm, dữ liệu, quy trình đang dùng; có bản thử nghiệm và tiêu chí nghiệm thu.",
 h1="AI Agent và tự~động hóa quy~trình",
 lead="AI Agent có thể đảm nhận phần việc lặp lại như tổng hợp, đối chiếu, soạn thảo và chuyển việc đúng người. BGM thiết kế Agent gắn với quy trình thật, kết nối với phần mềm đang dùng và giữ con người phê duyệt ở các điểm quyết định.",
 vd_h2="Khi việc lặp~lại chiếm hết thời~gian",
 van_de=["Nhân sự mất nhiều thời gian cho nhập liệu, tổng hợp báo cáo, đối chiếu số liệu.",
         "Dữ liệu nằm rải rác ở nhiều phần mềm, bảng tính và email.",
         "Đã thử công cụ tự động hóa nhưng dừng ở bản thử, chưa đưa vào vận hành.",
         "Lo ngại AI làm sai mà không ai phát hiện."],
 fit="Dành cho doanh nghiệp đã xác định được nghiệp vụ cần tự động hóa, hoặc đã có lộ trình AI.",
 how=[("Chia việc cho người và AI", "Mỗi quy trình được tách thành phần AI làm được và điểm bắt buộc người duyệt."),
      ("Kết nối với hệ thống hiện có", "Agent làm việc với phần mềm, dữ liệu và kênh liên lạc doanh nghiệp đang dùng, hạn chế thay đổi không cần thiết."),
      ("Thử nghiệm có tiêu chí", "Bản thử nghiệm (MVP) chạy trong phạm vi kiểm soát, đo chất lượng đầu ra, thời gian xử lý, độ ổn định và bảo mật trước khi mở rộng.")],
 os=AI_OS,
 out=["Thiết kế kiến trúc AI và luồng công việc", "AI Agent, AI Automation", "Bản thử nghiệm (MVP)", "Tài liệu hướng dẫn vận hành", "Tiêu chí nghiệm thu"],
 steps=[("Phân tích nghiệp vụ", "Mô tả quy trình hiện tại, dữ liệu vào ra và điểm cần người duyệt."),
        ai_steps[2], ai_steps[3], ai_steps[4]],
 faqs=[("AI Agent khác gì chatbot?", "Chatbot chủ yếu trả lời câu hỏi. AI Agent được giao một phần việc trong quy trình: đọc dữ liệu, xử lý theo quy tắc, tạo kết quả và chuyển cho người hoặc hệ thống tiếp theo."),
       ("Ai quản lý Agent sau khi bàn giao?", "Doanh nghiệp phân công người quản lý giải pháp ngay từ đầu; BGM hướng dẫn vận hành và bàn giao tài liệu."),
       ("Quy trình chưa chuẩn có làm được không?", "Nên chuẩn hóa phần quy trình liên quan trước. Khi quy trình và phân quyền chưa rõ, doanh nghiệp nên bắt đầu từ Tư vấn quản trị."),
       AI_API],
 posts=["ung-dung-ai-trong-quan-tri-nhan-su"], docs=["bang-cham-diem-bai-toan-ai"],
 cta_h="Trao~đổi về AI Agent cho doanh~nghiệp", cta_sub="Anh/chị mô tả quy trình đang tốn nhiều thao tác thủ công. Vui lòng không gửi dữ liệu nhạy cảm qua biểu mẫu.")

SUBS[("ai", "dashboard-kho-tri-thuc")] = dict(
 title="Dashboard quản trị và kho tri thức nội bộ với AI | BGM",
 desc="BGM xây dashboard giúp lãnh đạo theo dõi kinh doanh, nhân sự, vận hành từ dữ liệu sẵn có, và kho tri thức nội bộ tra cứu được, có phân quyền.",
 h1="Dashboard quản~trị và kho~tri~thức nội~bộ",
 lead="Lãnh đạo cần số liệu đúng lúc để ra quyết định; nhân viên cần tìm đúng quy trình, chính sách khi làm việc. BGM sắp xếp dữ liệu và tài liệu sẵn có thành dashboard quản trị và kho tri thức tra cứu được, có phân quyền.",
 vd_h2="Khi số~liệu và tài~liệu nằm rải~rác",
 van_de=["Báo cáo quản trị phải tổng hợp thủ công, đến khi có số thì đã muộn.",
         "Mỗi phòng một cách tính, số liệu giữa các báo cáo không khớp.",
         "Quy trình, chính sách nằm rải rác, nhân viên mới phải hỏi lại người cũ.",
         "Lo ngại tài liệu nội bộ bị truy cập bởi người không có quyền."],
 fit="Dành cho Ban điều hành và các phòng cần số liệu, tài liệu dùng chung một nguồn.",
 how=[("Chỉ số trước, biểu đồ sau", "Thống nhất lãnh đạo cần theo dõi chỉ số nào, định nghĩa và cách tính, rồi mới thiết kế dashboard."),
      ("Từ dữ liệu sẵn có", "Ưu tiên dữ liệu doanh nghiệp đang có; chỉ bổ sung cách thu thập khi chỉ số quan trọng chưa có nguồn."),
      ("Phân quyền theo vai trò", "Kho tri thức và dashboard được phân quyền truy cập theo vai trò, có ghi nhận ai duyệt kết quả AI.")],
 os=AI_OS,
 out=["Danh mục chỉ số quản trị và định nghĩa", "Dashboard cho kinh doanh, marketing, bán hàng, tài chính, nhân sự hoặc vận hành", "Kho tri thức quy trình, tài liệu, chính sách có phân quyền",
      "Ứng dụng nghiệp vụ theo bài toán (khi có trong phạm vi)", "Bản thử nghiệm (MVP), tài liệu hướng dẫn, tiêu chí nghiệm thu"],
 steps=[("Xác định nhu cầu", "Làm rõ ai dùng, dùng để quyết định việc gì, cần chỉ số hoặc tài liệu nào."),
        ("Rà soát dữ liệu và tài liệu", "Kiểm tra nguồn dữ liệu, chất lượng và quyền truy cập."),
        ("Xây dựng và thử nghiệm", "Dựng bản thử nghiệm với nhóm người dùng đầu tiên, đối chiếu số liệu."),
        ("Chuyển giao", "Hướng dẫn sử dụng, phân công người cập nhật và bàn giao tài liệu.")],
 faqs=[("Doanh nghiệp dùng nhiều phần mềm khác nhau thì có làm được không?", "Bước rà soát dữ liệu đánh giá khả năng kết nối của từng nguồn. Phần chưa kết nối được sẽ có phương án thu thập thay thế."),
       ("Kho tri thức có an toàn với tài liệu nội bộ không?", "Kho tri thức được phân quyền theo vai trò; dữ liệu định danh và dữ liệu nhạy cảm không đưa vào công cụ AI công cộng. Giải pháp được thiết kế theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15."),
       AI_API],
 posts=["ung-dung-ai-trong-quan-tri-nhan-su"], docs=[],
 cta_h="Trao~đổi về dashboard và kho~tri~thức", cta_sub="Anh/chị cho biết lãnh đạo đang cần theo dõi số liệu gì, hoặc tài liệu nào cần tra cứu. BGM sẽ trao đổi để xác định phạm vi.")

# Infographic Canva cho từng trang con (CEO 20/12): slug -> (tên ảnh, alt)
INFOG = {
  "he-thong-quan-tri-nhan-su-sme": ("nhan-su-vi-tri-mau", "4 mảnh ghép cho một vị trí mẫu: chức năng, mô tả công việc, KPI, nguyên tắc trả lương; sau đó nhân rộng toàn công ty"),
  "nang-luc-quan-ly-cap-trung": ("quan-ly-muc-tieu-phong", "Vòng lặp 4 phần: chuyển mục tiêu thành cam kết, giao rõ quyền hạn, theo dõi tiến độ, phản hồi và điều chỉnh"),
  "quan-tri-dieu-hanh-cho-ceo": ("ceo-giam-phu-thuoc", "4 bậc giảm phụ thuộc vào người đứng đầu: xác định quyết định đang dồn lên CEO, phân quyền cho quản lý, kiểm soát sau phân quyền, chuẩn bị đội ngũ kế cận"),
  "ai-cho-sales": ("sales-khong-bo-sot", "Quy trình 4 bước sau cuộc gặp: ghi nhận nhu cầu, theo dõi cam kết, chuẩn bị thư chăm sóc, nhắc bước tiếp theo; quản lý thấy cơ hội đang chững lại"),
  "ai-cho-marketing": ("marketing-phan-hoi-noi-dung", "Quy trình 4 bước: phân tích phản hồi, tìm căn cứ cho thông điệp, phát triển nội dung, đối chiếu kết quả"),
  "ai-hr-thuc-chien": ("hr-chia-viec-ai", "Phân chia công việc: AI Agent kiểm tra hồ sơ, phát hiện thông tin thiếu, bàn giao đúng người; phòng nhân sự duyệt kết quả và đo thời gian xử lý"),
  "ai-cho-nha-quan-ly": ("quan-ly-giam-sat-agent", "Vòng lặp 4 bước giao việc cho AI Agent: giao việc lặp lại, AI tổng hợp và đối chiếu, kiểm tra nguồn số liệu, xử lý việc chậm"),
  "ai-for-ceo": ("ceo-chon-bai-toan-ai", "Sơ đồ chọn bài toán AI: xét chi phí hiện tại, giá trị kỳ vọng và mức sẵn sàng của dữ liệu, lập kế hoạch thí điểm 90 ngày, rồi quyết định mở rộng hoặc dừng"),
  "dashboard-kho-tri-thuc": ("kho-tri-thuc", "Mô hình 3 tầng: dữ liệu và tài liệu sẵn có ở dưới, phân quyền theo vai trò ở giữa, Dashboard quản trị và Kho tri thức ở trên"),
  "ai-agent-tu-dong-hoa": ("ai-agent-nguoi-duyet", "Sơ đồ AI Agent: nhận dữ liệu từ phần mềm, bảng tính và email; AI Agent xử lý phần lặp lại; người duyệt kiểm tra; rồi ra kết quả"),
  "audit-lo-trinh-ai": ("lo-trinh-ai", "Lộ trình 4 bước từ khảo sát đến lộ trình AI: khảo sát; đánh giá mức sẵn sàng; chọn bài toán ưu tiên; lập lộ trình"),
  "quan-ly-cap-trung": ("tuyen-dung-4-buoc", "Sơ đồ 4 bước tuyển dụng quản lý cấp trung: phân tích vị trí; tìm kiếm và tiếp cận; sàng lọc và đánh giá; giới thiệu và hỗ trợ nhận việc"),
  "quan-ly-cap-cao": ("tuyen-dung-6-buoc-v2", "Sơ đồ 6 bước tuyển dụng quản lý cấp cao: tiếp nhận yêu cầu; phân tích vị trí và chân dung ứng viên; tìm kiếm và tiếp cận; sàng lọc và đánh giá; giới thiệu danh sách ngắn; hỗ trợ phỏng vấn và nhận việc"),
  "quy-trinh-van-hanh": ("quy-trinh-chuan-v2", "Sơ đồ quy trình chuẩn: đầu vào, các bước thực hiện, điểm kiểm soát, bàn giao giữa bộ phận, đầu ra; bên dưới là chỉ số đo hiệu quả vận hành và vòng cải tiến liên tục"),
  "khung-nang-luc": ("khung-nang-luc-mo-hinh-v2", "Sơ đồ khung năng lực: 3 nhóm năng lực cốt lõi, quản lý, chuyên môn; cấp độ thành thạo tăng dần; ứng dụng vào tuyển dụng, đánh giá, đào tạo và kế nhiệm"),
  "luong-3p": ("luong-3p-mo-hinh-v2", "Sơ đồ lương 3P: P1 vị trí, giá trị công việc; cộng P2 năng lực, năng lực người đảm nhận; cộng P3 kết quả, kết quả đạt được theo KPI; bằng thu nhập công bằng, có căn cứ"),
  "co-cau-to-chuc-phan-quyen": ("co-cau-raci-doa-v2", "Sơ đồ cơ cấu rõ, trách nhiệm rõ, phân quyền rõ: sơ đồ tổ chức; ma trận RACI gồm R người thực hiện, A người chịu trách nhiệm cuối cùng, C người được tham vấn, I người được thông báo; phân cấp phê duyệt DOA theo các cấp trưởng phòng, giám đốc, tổng giám đốc"),
  "chien-luoc-ke-hoach-nam": ("ogsm-ke-hoach-v2", "Sơ đồ từ định hướng đến kế hoạch năm: mô hình OGSM gồm O mục tiêu tổng, G mục tiêu cụ thể, S chiến lược, M thước đo; dẫn tới kế hoạch hành động và ngân sách năm (AOP); rồi nhịp theo dõi tháng, quý"),
  "bsc-kpi-okr": ("kpi-phan-bo-v2", "Sơ đồ phân bổ mục tiêu: chiến lược và mục tiêu năm, bản đồ chiến lược BSC với 4 góc nhìn tài chính, khách hàng, quy trình nội bộ, học hỏi và phát triển, rồi KPI cấp doanh nghiệp, KPI phòng ban, KPI cá nhân; song song là OKR cho mục tiêu đột phá theo quý, theo dõi và rà soát định kỳ"),
}
def infog_html(slug):
    if slug not in INFOG: return ""
    n, alt = INFOG[slug]
    return f'<figure class="infographic__fig infographic__fig--in" data-unveil>{pic_img(n, alt, 1600, 900, "(min-width:80em) 75rem, 100vw")}</figure>'

# ---------------------------------------------------------------- DỰNG TRANG
def sub_page(k, slug, d):
    _, full, short, href = next(f for f in FIELDS if f[0] == k)
    subs = SUBNAV[k]; label = next(lb for sl, lb, _ in subs if sl == slug); path = sub_href(k, slug)
    toc = [("van-de", d.get("vd_eyebrow", "Vấn đề thường gặp")), ("cach-lam", "Cách BGM làm")]
    if d.get("extra"): toc.append(("chuong-trinh", "Chương trình"))
    toc += [("dau-ra", "Doanh nghiệp nhận được"), ("quy-trinh", "Quy trình"), ("hoi-dap", "Câu hỏi thường gặp")]
    posts = [POST_BY_SLUG[s] for s in d.get("posts", []) if s in POST_BY_SLUG]
    read = "".join(f'<a href="{p["path"]}"><span><b>Bài viết</b> – {p["title"]}</span>{A}</a>' for p in posts)
    read += "".join(f'<a href="{TN_PAGE}#{x}"><span><b>Tài liệu</b> – {DOC_NAMES[x]}</span>{A}</a>' for x in d.get("docs", []))
    read_html = f'''<div class="read-more" data-reveal style="margin-top:var(--sp-8)"><h3 class="sub-h">Đọc thêm và tài~liệu liên~quan</h3>
    <nav class="mini-links mini-links--1" aria-label="Đọc thêm">{read}</nav></div>''' if read else ""
    sib = [(sl, lb, ds) for sl, lb, ds in subs if sl != slug]
    sib_cards = "".join(f'<a class="pkg" href="{sub_href(k, sl)}" data-reveal style="--i:{i % 3}"><h3>{lb}</h3><p>{ds}</p><span class="link-arrow">Xem gói này {A}</span></a>' for i, (sl, lb, ds) in enumerate(sib))
    extra = d["extra"]() if d.get("extra") else ""
    os_html = os_link(*d["os"]) if d.get("os") else ""
    steps = d["steps"]; scls = d.get("steps_cls", "steps--4")
    track = "" if scls == "steps--6" else '<div class="steps__track" aria-hidden="true"><i></i></div>'
    body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero(label, d["h1"], d["lead"], d.get("cta_btn", "Gửi yêu cầu tư vấn"), toc, eyebrow=full, parent=(full, href), img=SUB_HERO.get(slug))}

<section class="section section--white" id="van-de" aria-labelledby="vd-title"><div class="container split">
  <div class="section-head" data-reveal><p class="eyebrow">{d.get("vd_eyebrow", "Vấn đề thường gặp")}</p><h2 id="vd-title">{d["vd_h2"]}</h2>{f'<p class="lead">{d["fit"]}</p>' if d.get("fit") else ""}</div>
  <ul class="check-list" data-reveal style="--i:1">{li(d["van_de"], DOT)}</ul>
</div></section>

<section class="section" id="cach-lam" aria-labelledby="cl-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Cách BGM làm</p><h2 id="cl-title">Cách BGM triển~khai gói này</h2></div>
  {infog_html(slug)}
  <ul class="mini-rules">{"".join(f'<li class="mini-rule" data-reveal style="--i:{i}"><h3>{t}</h3><p>{b}</p></li>' for i, (t, b) in enumerate(d["how"]))}</ul>
  {os_html}
</div></section>
{extra}
<section class="section section--white" id="dau-ra" aria-labelledby="dr-title"><div class="container">
  <div class="section-head" data-reveal style="margin-bottom:0"><p class="eyebrow">Đầu ra</p><h2 id="dr-title">Doanh~nghiệp nhận được</h2><p class="lead">Tùy phạm vi đã thống nhất, sản phẩm có thể gồm:</p></div>
  <ul class="deliver" data-reveal style="--i:1">{"".join(f"<li>{C}{x}</li>" for x in d["out"])}</ul>
  <p class="note">Phạm vi, thời gian và danh mục sản phẩm cụ thể được ghi trong hợp đồng. <strong>Chi phí:</strong> báo giá theo nhu cầu và phạm vi công việc; không áp dụng bảng giá cố định.</p>
</div></section>

<section class="section" id="quy-trinh" aria-labelledby="qt-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Quy trình</p><h2 id="qt-title">{d.get("steps_h2", "4 bước triển~khai")}</h2></div>
  <div class="steps {scls}">{track}<ol>{steps_html(steps)}</ol></div>
</div></section>

<section class="section section--white" id="hoi-dap" aria-labelledby="faq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Câu hỏi thường gặp</p><h2 id="faq-title">Câu~hỏi về {label[0].lower() + label[1:] if not label.startswith(("AI", "BSC", "Dashboard")) else label}</h2></div>
  <div class="faq" data-reveal style="--i:1">{faq_html(d["faqs"])}</div>
  {read_html}
</div></section>

<section class="section" aria-labelledby="gk-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">{full}</p><h2 id="gk-title">Các gói khác trong {short.lower() if k != "ai" else short}</h2></div>
  <div class="pkgs{" pkgs--3" if len(sib) >= 3 else ""}">{sib_cards}</div>
  <p class="pkg-note"><a class="link-arrow" href="{href}">Xem tổng quan {full} {A}</a></p>
</div></section>

{consult(k if k != "td" else "td", d["cta_h"], d["cta_sub"], variant=d.get("variant", "consult"), btn=d.get("cta_btn", "Gửi yêu cầu tư vấn"))}
</main>
'''
    svc_ld = [{"@type": "Service", "@id": SITE + path + "#dich-vu", "name": label, "serviceType": label, "url": SITE + path,
               "description": d["desc"], "areaServed": {"@type": "Country", "name": "Việt Nam"}, "inLanguage": "vi",
               "isRelatedTo": {"@type": "Service", "@id": SITE + href + "#dich-vu", "name": full},
               "provider": {"@type": "ProfessionalService", "@id": SITE + "/#org", "name": ORG_NAME, "url": SITE + "/"}}]
    cta_lbl = "Gửi yêu cầu" if d.get("variant") == "recruit" else "Đăng ký tư vấn"
    return page(d["title"], d["desc"], body, k, (cta_lbl, "#dang-ky"), "Gửi yêu cầu", path=path,
                crumbs=[(full, href), (label, path)], faqs=d["faqs"], ld=svc_ld)

for (k, slug), d in SUBS.items():
    if k in SUBNAV and any(sl == slug for sl, _, _ in SUBNAV[k]):
        sub_page(k, slug, d)


# ---------------------------------------------------------------- KHÓA ĐÀO TẠO (8 trang, nội dung lấy đúng từ ngophumanh.com/dao-tao)
COURSE_REL = {  # bài viết, tài liệu liên quan trên web BGM
 "quan-tri-dieu-hanh-cho-ceo": (["tai-cau-truc-to-chuc-khi-nao-va-lam-the-nao", "phat-trien-quan-ly-cap-trung"], []),
 "nang-luc-quan-ly-cap-trung": (["phat-trien-quan-ly-cap-trung"], ["mau-mo-ta-cong-viec"]),
 "he-thong-quan-tri-nhan-su-sme": (["dau-hieu-can-chuan-hoa-he-thong-nhan-su", "luong-3p-bat-dau-tu-dau"], ["checklist-he-thong-nhan-su", "mau-mo-ta-cong-viec", "checklist-trien-khai-luong-3p"]),
 "ai-for-ceo": (["ung-dung-ai-trong-quan-tri-nhan-su"], ["bang-cham-diem-bai-toan-ai"]),
 "ai-cho-nha-quan-ly": (["ung-dung-ai-trong-quan-tri-nhan-su"], ["bang-cham-diem-bai-toan-ai"]),
 "ai-hr-thuc-chien": (["ung-dung-ai-trong-quan-tri-nhan-su"], ["bang-cham-diem-bai-toan-ai"]),
 "ai-cho-marketing": ([], ["bang-cham-diem-bai-toan-ai"]),
 "ai-cho-sales": ([], ["bang-cham-diem-bai-toan-ai"]),
}
COURSE_FAQ = [faqs_dt[0], faqs_dt[1], next(x for x in faqs_dt if x[0].startswith("Chi phí"))]

def infog_khoa(slug):
    h = infog_html(slug)
    return f'<div class="container" style="margin-top:var(--sp-8)">{h}</div>' if h else ""

def course_page(i, g, gl, name, sub, who, val, more):
    _, full, short, href = next(f for f in FIELDS if f[0] == "dt")
    slug = COURSE_SLUG[name]; path = course_href(name)
    posts, docs = COURSE_REL.get(slug, ([], []))
    read = "".join(f'<a href="{POST_BY_SLUG[x]["path"]}"><span><b>Bài viết</b> – {POST_BY_SLUG[x]["title"]}</span>{A}</a>' for x in posts if x in POST_BY_SLUG)
    read += "".join(f'<a href="{TN_PAGE}#{x}"><span><b>Tài liệu</b> – {DOC_NAMES[x]}</span>{A}</a>' for x in docs)
    read_html = f'''<div class="read-more" data-reveal style="margin-top:var(--sp-8)"><h3 class="sub-h">Đọc thêm và tài~liệu liên~quan</h3>
    <nav class="mini-links mini-links--1" aria-label="Đọc thêm">{read}</nav></div>''' if read else ""
    sib = [p for p in programs if p[0] == g and p[2] != name]
    sib_cards = "".join(f'<a class="pkg" href="{course_href(p[2])}" data-reveal style="--i:{j % 3}"><h3>{p[2]}</h3><p>{p[3]}</p><span class="link-arrow">Xem khóa này {A}</span></a>' for j, p in enumerate(sib))
    toc = [("gia-tri", "Giá trị của khóa học"), ("to-chuc", "Hình thức và quy trình"), ("hoi-dap", "Câu hỏi thường gặp"), ("khoa-khac", "Các khóa khác")]
    body = f'''
<main id="noi-dung" tabindex="-1">
{page_hero(name, name, sub + ".", "Gửi yêu cầu đào tạo", toc, eyebrow=gl, parent=(full, href))}

<section class="section section--white" id="gia-tri" aria-labelledby="gt-title"><div class="container split">
  <div class="section-head" data-reveal><p class="eyebrow">{gl}</p><h2 id="gt-title">Giá~trị của khóa~học</h2></div>
  <div data-reveal style="--i:1">
    <p class="lead">{val}</p>
    <p class="program__who" style="margin-top:var(--sp-5)"><b>Đối tượng:</b> {who}</p>
    <p class="program__who"><b>Thời lượng:</b> theo yêu cầu và nội dung chương trình.</p>
    {more}
  </div>
</div>{infog_khoa(slug)}</section>

<section class="section" id="to-chuc" aria-labelledby="tc-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Hình thức tổ chức</p><h2 id="tc-title">Thiết~kế theo nhu~cầu của doanh~nghiệp</h2>
    <p class="lead">Mỗi chương trình bắt đầu bằng khảo sát nhu cầu và đối tượng học viên, rồi được thiết kế theo ngành nghề, công việc và trình độ thực tế.</p></div>
  <ul class="formats" data-reveal>{"".join(f"<li><b>{t}</b> {d}</li>" for t, d in dt_formats)}</ul>
  <h3 class="sub-h" data-reveal>Quy~trình thiết~kế chương~trình</h3>
  <div class="steps steps--4"><div class="steps__track" aria-hidden="true"><i></i></div><ol>{steps_html(dt_steps)}</ol></div>
  <h3 class="sub-h" data-reveal style="margin-top:var(--sp-8)">Doanh~nghiệp nhận được</h3>
  <ul class="deliver" data-reveal>{dt_deliver}</ul>
</div></section>

<section class="section section--white" id="hoi-dap" aria-labelledby="faq-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">Câu hỏi thường gặp</p><h2 id="faq-title">Câu~hỏi về khóa~học</h2></div>
  <div class="faq" data-reveal style="--i:1">{faq_html(COURSE_FAQ)}</div>
  {read_html}
</div></section>

<section class="section" id="khoa-khac" aria-labelledby="kk-title"><div class="container">
  <div class="section-head" data-reveal><p class="eyebrow">{gl}</p><h2 id="kk-title">Các khóa khác trong chương~trình</h2></div>
  <div class="pkgs{" pkgs--3" if len(sib) >= 3 else ""}">{sib_cards}</div>
  <p class="pkg-note"><a class="link-arrow" href="{href}#chuong-trinh">Xem cả 8 khóa đào tạo {A}</a></p>
</div></section>

{consult("dt", f"Trao~đổi về khóa {name}", "Anh/chị cho biết đối tượng học viên và thay đổi doanh nghiệp mong đợi. BGM sẽ đề xuất nội dung và hình thức phù hợp.", btn="Gửi yêu cầu đào tạo")}
</main>
'''
    ld = [{"@type": "Course", "@id": SITE + path + "#khoa-hoc", "name": name, "description": f"{sub}. {val}", "url": SITE + path, "inLanguage": "vi",
           "provider": {"@type": "ProfessionalService", "@id": SITE + "/#org", "name": ORG_NAME, "url": SITE + "/"}}]
    desc = f"{name}: {sub[0].lower() + sub[1:]}. Đối tượng: {who[0].lower() + who[1:] if not who.startswith(('CEO', 'HRD')) else who}"
    return page(f"{name} | Đào tạo BGM", desc, body, "dt", ("Gửi yêu cầu", "#dang-ky"), "Gửi yêu cầu", path=path,
                crumbs=[(full, href), (name, path)], faqs=COURSE_FAQ, ld=ld)

for _i, _p in enumerate(programs):
    course_page(_i, *_p)
