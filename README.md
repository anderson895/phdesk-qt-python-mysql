# PHdesk Student App · Qt Designer + Python + MySQL (XAMPP)

Ang source code ng PHdesk tutorial na **I-connect ang Qt Designer + Python sa MySQL (XAMPP)**. Isang simpleng desktop app ito: mag-type ng name at course, i-Save, at makikita ito sa table at sa database.

## Laman ng repo

| File | Ano ito |
|---|---|
| `main.py` | Ang Python code: connection, `load_data()` (SELECT) at `save_data()` (INSERT) |
| `phdesk_form.ui` | Ang form na ginawa sa Qt Designer (`txtName`, `txtCourse`, `btnSave`, `tableStudents`) |
| `database.sql` | Gagawa ng database na `phdesk_db` at ng table na `students` |
| `requirements.txt` | Ang mga package na na-test sa tutorial |

## Mga kailangan

- **Python 3.10 o 3.11** (na-test sa 3.10). Ang `pyqt5-tools`, na nagbibigay ng Qt Designer, ay walang Windows install para sa Python 3.12 pataas.
- **XAMPP** (MySQL + phpMyAdmin)
- **VS Code** o kahit anong editor

## Paano patakbuhin

1. Sa **XAMPP Control Panel**, i-Start ang **Apache** at ang **MySQL**. Dapat naka-green ang MySQL.
2. Buksan ang `localhost/phpmyadmin`, pumunta sa **Import**, at piliin ang `database.sql`.
3. Sa terminal, sa loob ng folder na ito:

   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python main.py
   ```

4. Lalabas sa terminal ang **Connected sa database!**, tapos ang app. Mag-type ng name at course, tapos **Save**.

Para buksan ang form sa Qt Designer: `pyqt5-tools designer` (naka-activate ang venv), tapos buksan ang `phdesk_form.ui`.

## Tandaan

- Unahin ang `import mysql.connector` bago ang PyQt5. Sa test namin, kapag nauna ang PyQt5, biglang nagsasara ang app nang walang error message.
- Kailangan ang `db.commit()` pagkatapos ng INSERT. Kapag wala ito, hindi talaga mase-save ang data.
- Ang `%s` sa SQL ang nagpapasa ng values nang ligtas. Huwag idikit mismo ang text sa query.
- `root` na walang password ang default ng XAMPP. Para lang ito sa local na practice; lagyan ng password kapag totoong project na.

## Karaniwang errors

| Error | Ibig sabihin |
|---|---|
| `2003` | Naka-stop ang MySQL sa XAMPP |
| `1045` | Mali ang user o password |
| `1049` | Mali ang pangalan ng database |
| `AttributeError ... 'txtname'` | Mali ang objectName (case-sensitive) |
| `FileNotFoundError ... phdesk_form.ui` | I-run ang `python main.py` mula sa folder na ito |

---

Para sa PHdesk subscribers. Nasa subscriber group ang learning guide (PDF na may lessons, Basic Quiz at Assignments).
