from odoo import models, fields

class ProjectIHT(models.Model):
    _inherit = "project.project"

    lokasi_proyek = fields.Text(
        string="Lokasi Proyek"
    )
    source_aplikasi_pendukung = fields.Char(
        string="Source Aplikasi Pendukung",
        help="Masukkan URL",
    )
 daftar_pekerja_remote = fields.One2many(
        'project.remote.employee',  # model anak
        'project_id',               # relasi ke project
        string="Daftar Pekerja Remote"
    )
