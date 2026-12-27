import base64, hashlib
A = env["ir.attachment"]
data = b"%PDF-1.4 probe\n"
att = A.create({"name": "kan35_probe.pdf", "datas": base64.b64encode(data).decode(), "mimetype": "application/pdf"})
print("CREATED", att.id, "store_fname", att.store_fname, "file_size", att.file_size)
print("READBACK_OK", base64.b64decode(att.datas) == data)
print("CHECKSUM", att.checksum, "SHA1_OK", att.checksum == hashlib.sha1(data).hexdigest())
env.cr.rollback()
