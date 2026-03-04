from django.conf import settings
from django.template import Context, Template
from django.test.utils import override_settings
from django.test import TestCase



class TemplateTagTest(TestCase):
    # Set the Ember style settings to true here
    @override_settings(USE_EMBER_STYLE_ATTRS=False)
    def test_rendering(self):
        """
        Tests that {{}} tags are well escaped.
        """
        t = Template("""
            {% load i18n templatetag_handlebars %}
            
            <head>
                {% handlebars_js %}
            </head>
            
            {% tplhandlebars "tpl-testing" %}
                {% trans "with translation" %}
                {{name}}
                <p>{{{rawname}}}</p>
                {# works with comments too #}
            {% endtplhandlebars %}
            """)
        c = Context()
        rendered = t.render(c)
        
        self.assertFalse(settings.USE_EMBER_STYLE_ATTRS)
        self.assertTrue('handlebars.js"></script>' in rendered)
        self.assertTrue('<script id="tpl-testing" type="text/x-handlebars-template">' in rendered)
        self.assertTrue('{{name}}' in rendered)
        self.assertTrue('{{{rawname}}}' in rendered)
        self.assertTrue('with translation' in rendered)
        # Those should not be rendered :
        self.assertTrue('{% trans %}' not in rendered)
        self.assertTrue('comments' not in rendered)
        # HTML should not be escaped
        self.assertTrue('<p>' in rendered)
        self.assertTrue('</p>' in rendered)

    # Set the Ember style settings to true here
    @override_settings(USE_EMBER_STYLE_ATTRS=True)
    def test_emberjs_rendering(self):
        """
        Duplicate the previous test, except this time turn
        EMBERJS rendering ON
        Tests that {{}} tags are well escaped.
        """
        t = Template("""
            {% load i18n templatetag_handlebars %}
            
            <head>
                {% handlebars_js %}
            </head>
            
            {% tplhandlebars "tpl-testing" %}
                {% trans "with translation" %}
                <p>{{name}}</p>
                {{{rawname}}}
                {# works with comments too #}
            {% endtplhandlebars %}
            """)
        c = Context()
        rendered = t.render(c)

        self.assertTrue(settings.USE_EMBER_STYLE_ATTRS)
        self.assertTrue('handlebars.js"></script>' in rendered)
        self.assertTrue('<script type="text/x-handlebars" data-template-name="tpl-testing">' in rendered)
        self.assertTrue('{{name}}' in rendered)
        self.assertTrue('{{{rawname}}}' in rendered)
        self.assertTrue('with translation' in rendered)
        # Those should not be rendered :
        self.assertTrue('{% trans %}' not in rendered)
        self.assertTrue('comments' not in rendered)
        # HTML should not be escaped
        self.assertTrue('<p>' in rendered)
        self.assertTrue('</p>' in rendered)

