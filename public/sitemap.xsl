<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:sitemap="http://www.sitemaps.org/schemas/sitemap/0.9">
  <xsl:output method="html" version="1.0" encoding="UTF-8" indent="yes"/>
  <xsl:template match="/">
    <html lang="en">
      <head>
        <meta charset="utf-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1"/>
        <title>XML Sitemap | Tulsa Water Damage Repair</title>
        <style>
          *{box-sizing:border-box}
          body{margin:0;font-family:Georgia,'Times New Roman',serif;background:#faf5ec;color:#3d2415}
          .wrap{max-width:980px;margin:0 auto;padding:48px 20px 64px}
          .brand{font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:#b45a28;font-weight:bold}
          h1{font-size:40px;line-height:1.1;margin:10px 0 8px;color:#54331f}
          p.sub{font-family:Arial,Helvetica,sans-serif;font-size:16px;color:#6b4a33;margin:0 0 28px}
          table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #ead9c2;border-radius:14px;overflow:hidden;box-shadow:0 18px 40px rgba(84,51,31,.12)}
          th{background:#54331f;color:#faf5ec;text-align:left;font-family:Arial,Helvetica,sans-serif;font-size:14px;letter-spacing:.06em;text-transform:uppercase;padding:14px 18px}
          td{padding:13px 18px;border-top:1px solid #f0e4d2;font-family:Arial,Helvetica,sans-serif;font-size:15px;vertical-align:top}
          tr:nth-child(even) td{background:#fdf9f2}
          a{color:#b45a28;text-decoration:none;font-weight:bold;word-break:break-all}
          a:hover{text-decoration:underline}
          td.date{white-space:nowrap;color:#6b4a33}
          .count{font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#6b4a33;margin-top:18px}
        </style>
      </head>
      <body>
        <div class="wrap">
          <div class="brand">Tulsa Water Damage Repair</div>
          <h1>XML Sitemap</h1>
          <p class="sub">This sitemap lists every page on the site for search engines. Click any URL to open it.</p>
          <table>
            <thead>
              <tr><th>URL</th><th>Last modified</th></tr>
            </thead>
            <tbody>
              <xsl:for-each select="sitemap:urlset/sitemap:url">
                <tr>
                  <td><a href="{sitemap:loc}"><xsl:value-of select="sitemap:loc"/></a></td>
                  <td class="date"><xsl:value-of select="sitemap:lastmod"/></td>
                </tr>
              </xsl:for-each>
              <xsl:for-each select="sitemap:sitemapindex/sitemap:sitemap">
                <tr>
                  <td><a href="{sitemap:loc}"><xsl:value-of select="sitemap:loc"/></a></td>
                  <td class="date"><xsl:value-of select="sitemap:lastmod"/></td>
                </tr>
              </xsl:for-each>
            </tbody>
          </table>
          <p class="count">
            <xsl:value-of select="count(sitemap:urlset/sitemap:url) + count(sitemap:sitemapindex/sitemap:sitemap)"/>
            <xsl:text> URL(s) listed.</xsl:text>
          </p>
        </div>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
