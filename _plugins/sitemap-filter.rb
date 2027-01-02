# Keeps pages that are not worth a search result out of sitemap.xml:
# redirects, tag/category/year archives, and the one-line entries behind /news/.
module Jekyll
  class SitemapFilter < Generator
    safe true
    priority :low # after jekyll-archives, before jekyll-sitemap

    def generate(site)
      site.pages.each do |page|
        archive = page.class.name.start_with?('Jekyll::Archives')
        page.data['sitemap'] = false if archive || page.data['redirect'] || page.data['noindex']
        page.data['noindex'] = 'follow' if archive
      end
      news = site.collections['news']
      return unless news

      news.docs.each do |doc|
        doc.data['sitemap'] = false
        doc.data['noindex'] = 'follow'
      end
    end
  end
end
