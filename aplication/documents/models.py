from django.db import models

# document model.
class PgeDocument(models.Model):
    id = models.AutoField(primary_key=True, help_text='unique identification key field')
    pge_document_code = models.CharField(max_length=50, blank=True, help_text='unique code validation of document')
    group = models.CharField(max_length=10, blank=True, help_text='affiliation group')

    class Meta:
        indexes = [
            models.Index(fields=['pge_document_code']),
            models.Index(fields=['group']),
            models.Index(fields=['pge_document_code', 'group'])
        ]
