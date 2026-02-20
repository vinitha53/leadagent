# LLM-Powered Lead Generation Agent
import openai
import json
import os
from typing import Dict, List, Tuple
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LLMLeadAgent:
    """
    AI-powered Lead Generation Agent using LLM for classification and email generation
    """
    
    def __init__(self, api_key: str = None, model: str = "gpt-3.5-turbo"):
        """
        Initialize the LLM Lead Agent
        
        Args:
            api_key: OpenAI API key (if None, will try to get from environment)
            model: LLM model to use
        """
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.model = model
        
        if not self.api_key:
            logger.warning("No OpenAI API key provided. Using fallback rule-based classification.")
            self.use_llm = False
        else:
            openai.api_key = self.api_key
            self.use_llm = True
            logger.info(f"LLM Agent initialized with model: {model}")
    
    def classify_lead(self, name: str, email: str, phone: str, course_interest: str, notes: str) -> str:
        """
        Classify lead using LLM or fallback to rule-based classification
        
        Args:
            name: Lead's name
            email: Lead's email
            phone: Lead's phone
            course_interest: Course they're interested in
            notes: Additional notes/comments
            
        Returns:
            Classification: 'Hot', 'Warm', or 'Cold'
        """
        if self.use_llm:
            return self._llm_classify_lead(name, email, phone, course_interest, notes)
        else:
            return self._rule_based_classify_lead(notes, course_interest)
    
    def _llm_classify_lead(self, name: str, email: str, phone: str, course_interest: str, notes: str) -> str:
        """
        Use LLM to classify the lead based on all available information
        """
        prompt = f"""
        You are a professional lead classification expert for an educational institute. 
        Analyze the following lead information and classify them into one of three categories:

        CLASSIFICATION CRITERIA:
        - HOT LEAD: Shows immediate interest, urgency, ready to enroll, has specific requirements, mentions deadlines
        - WARM LEAD: Shows genuine interest, asks for information, wants to learn more, comparing options
        - COLD LEAD: Just browsing, uncertain about timing, general inquiry, non-committal language

        LEAD INFORMATION:
        Name: {name}
        Email: {email}
        Phone: {phone}
        Course Interest: {course_interest}
        Notes/Comments: {notes}

        INSTRUCTIONS:
        1. Analyze the language, urgency, specificity, and engagement level
        2. Consider the completeness of information provided
        3. Look for buying signals and intent indicators
        4. Classify as exactly one word: "Hot", "Warm", or "Cold"
        5. Be decisive - avoid middle classifications

        CLASSIFICATION:
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a lead classification expert. Respond with only one word: Hot, Warm, or Cold."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=10,
                temperature=0.3
            )
            
            classification = response.choices[0].message.content.strip().title()
            
            # Validate classification
            if classification not in ['Hot', 'Warm', 'Cold']:
                logger.warning(f"Invalid LLM classification: {classification}. Using fallback.")
                return self._rule_based_classify_lead(notes, course_interest)
            
            logger.info(f"LLM classified lead {name} as: {classification}")
            return classification
            
        except Exception as e:
            logger.error(f"LLM classification failed: {str(e)}. Using fallback.")
            return self._rule_based_classify_lead(notes, course_interest)
    
    def _rule_based_classify_lead(self, notes: str, course_interest: str) -> str:
        """
        Fallback rule-based classification
        """
        text = f"{notes} {course_interest}".lower()
        
        hot_keywords = ['immediately', 'urgent', 'asap', 'now', 'today', 'interested', 
                       'want to start', 'ready to join', 'serious', 'committed']
        warm_keywords = ['considering', 'thinking about', 'tell me more', 'information', 
                        'details', 'demo', 'schedule', 'price']
        cold_keywords = ['exploring', 'maybe', 'future', 'not sure', 'thinking', 'someday']
        
        hot_score = sum(1 for keyword in hot_keywords if keyword in text)
        warm_score = sum(1 for keyword in warm_keywords if keyword in text)
        cold_score = sum(1 for keyword in cold_keywords if keyword in text)
        
        if hot_score > 0:
            return 'Hot'
        elif warm_score > 0:
            return 'Warm'
        elif cold_score > 0:
            return 'Cold'
        else:
            return 'Cold'
    
    def generate_email_template(self, name: str, email: str, course_interest: str, 
                              lead_category: str, notes: str) -> str:
        """
        Generate personalized email template using LLM
        
        Args:
            name: Lead's name
            email: Lead's email  
            course_interest: Course they're interested in
            lead_category: Hot/Warm/Cold classification
            notes: Additional context
            
        Returns:
            Generated email template
        """
        if self.use_llm:
            return self._llm_generate_email(name, email, course_interest, lead_category, notes)
        else:
            return self._template_generate_email(name, course_interest, lead_category)
    
    def _llm_generate_email(self, name: str, email: str, course_interest: str, 
                           lead_category: str, notes: str) -> str:
        """
        Use LLM to generate personalized email template
        """
        prompt = f"""
        You are a professional email marketing specialist for an educational institute. 
        Generate a personalized email template for the following lead:

        LEAD DETAILS:
        Name: {name}
        Email: {email}
        Course Interest: {course_interest}
        Lead Category: {lead_category}
        Notes: {notes}

        EMAIL REQUIREMENTS:
        - Professional yet friendly tone
        - Personalized to the lead's specific situation
        - Include relevant course information
        - Clear call-to-action
        - Appropriate urgency level based on lead category

        CATEGORY-SPECIFIC GUIDELINES:
        - HOT LEAD: Create urgency, limited-time offers, immediate action required
        - WARM LEAD: Provide detailed information, benefits, social proof, nurturing approach
        - COLD LEAD: Educational content, trust-building, no pressure, value-first approach

        STRUCTURE:
        - Subject line
        - Personalized greeting
        - Value proposition
        - Course-specific benefits
        - Clear next steps
        - Professional signature

        Generate a complete email template:
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert email marketer. Create professional, personalized email templates for educational leads."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=800,
                temperature=0.7
            )
            
            email_template = response.choices[0].message.content.strip()
            logger.info(f"Generated LLM email template for {name} ({lead_category})")
            return email_template
            
        except Exception as e:
            logger.error(f"LLM email generation failed: {str(e)}. Using fallback template.")
            return self._template_generate_email(name, course_interest, lead_category)
    
    def _template_generate_email(self, name: str, course_interest: str, lead_category: str) -> str:
        """
        Fallback template-based email generation
        """
        templates = {
            'Hot': f"""
Subject: Immediate Enrollment Available - {course_interest} Course for {name}

Dear {name},

🔥 URGENT: Limited seats available for immediate enrollment!

Thank you for your interest in our {course_interest} course. Based on your inquiry, I can see you're ready to start your learning journey right away.

IMMEDIATE BENEFITS:
✅ Start this week with live sessions
✅ 1-on-1 mentor assigned within 24 hours  
✅ Industry-relevant projects from day 1
✅ Job placement assistance included

SPECIAL OFFER (Next 24 hours only):
🎯 20% Early Bird Discount
🎯 Free career counseling session
🎯 Lifetime access to updated content

NEXT STEPS:
1. Reply to confirm your enrollment
2. Call +91-XXXX-XXXX for immediate assistance
3. Reserve your seat now: [Enrollment Link]

Don't wait - only 3 seats left for this batch!

Best regards,
Admissions Team
[Institute Name]
""",
            'Warm': f"""
Subject: Complete {course_interest} Course Guide for {name}

Dear {name},

Thank you for your interest in our {course_interest} course!

I understand you're exploring your options, and I'd love to help you make an informed decision about your career growth.

WHAT MAKES US DIFFERENT:
📚 Industry-expert instructors with 10+ years experience
🎯 Hands-on projects with real companies
🏆 95% placement record in top companies
💼 Dedicated career support team

COURSE HIGHLIGHTS:
- Duration: Flexible 4-6 months
- Format: Weekend/Evening batches available
- Certification: Industry-recognized certificate
- Support: Lifetime doubt resolution

NEXT STEPS:
📞 Free career counseling call - Schedule here: [Calendar Link]
📋 Download detailed curriculum: [PDF Link]
💬 Chat with our alumni: [WhatsApp Group]

Would you like to schedule a quick 15-minute call to discuss your goals?

Best regards,
Course Advisory Team
[Institute Name]
""",
            'Cold': f"""
Subject: Welcome to [Institute Name] Learning Community, {name}!

Dear {name},

Welcome to our learning community! 🎉

Whether you're exploring career options or planning your next step, we're here to support your journey.

POPULAR LEARNING PATHS:
🚀 {course_interest} (Since you showed interest)
💻 Web Development
📊 Data Science  
🎨 UI/UX Design
📱 Mobile App Development

FREE RESOURCES FOR YOU:
📖 Career roadmap guide
🎥 Free introductory webinars
📝 Skill assessment test
👥 Join our learning community

NO PRESSURE - JUST VALUE:
Take your time to explore. When you're ready, we'll be here to guide you toward the right program for your goals.

🔗 Explore all courses: [Website Link]
📧 Stay updated: Subscribe to our newsletter
💬 Connect with us: [Social Media Links]

Happy learning!

Learning Community Team
[Institute Name]

P.S. Reply with "GUIDE" to get our free career transition guide!
"""
        }
        
        return templates.get(lead_category, templates['Cold'])
    
    def process_lead_batch(self, leads_data: List[Dict]) -> List[Dict]:
        """
        Process multiple leads using LLM for classification and email generation
        
        Args:
            leads_data: List of lead dictionaries with keys: name, email, phone, course_interest, notes
            
        Returns:
            List of processed leads with classification and email templates
        """
        processed_leads = []
        
        for lead_data in leads_data:
            try:
                # Extract lead information
                name = lead_data.get('name', '')
                email = lead_data.get('email', '')
                phone = lead_data.get('phone', '')
                course_interest = lead_data.get('course_interest', '')
                notes = lead_data.get('notes', '')
                
                # Classify lead using LLM
                classification = self.classify_lead(name, email, phone, course_interest, notes)
                
                # Generate email template using LLM
                email_template = self.generate_email_template(
                    name, email, course_interest, classification, notes
                )
                
                # Add processed information
                processed_lead = lead_data.copy()
                processed_lead['lead_category'] = classification
                processed_lead['email_template'] = email_template
                processed_lead['processed_at'] = datetime.utcnow().isoformat()
                
                processed_leads.append(processed_lead)
                
                logger.info(f"Processed lead: {name} -> {classification}")
                
            except Exception as e:
                logger.error(f"Error processing lead {lead_data.get('name', 'Unknown')}: {str(e)}")
                # Add with fallback classification
                processed_lead = lead_data.copy()
                processed_lead['lead_category'] = 'Cold'
                processed_lead['email_template'] = self._template_generate_email(
                    lead_data.get('name', ''), lead_data.get('course_interest', ''), 'Cold'
                )
                processed_lead['processed_at'] = datetime.utcnow().isoformat()
                processed_lead['error'] = str(e)
                processed_leads.append(processed_lead)
        
        return processed_leads
    
    def analyze_lead_insights(self, leads_data: List[Dict]) -> Dict:
        """
        Generate insights about the lead data using LLM
        
        Args:
            leads_data: List of processed leads
            
        Returns:
            Dictionary with insights and recommendations
        """
        if not self.use_llm or not leads_data:
            return {"error": "LLM not available or no leads data"}
        
        # Prepare summary data
        total_leads = len(leads_data)
        hot_leads = len([l for l in leads_data if l.get('lead_category') == 'Hot'])
        warm_leads = len([l for l in leads_data if l.get('lead_category') == 'Warm'])
        cold_leads = len([l for l in leads_data if l.get('lead_category') == 'Cold'])
        
        courses = [l.get('course_interest', '') for l in leads_data if l.get('course_interest')]
        course_summary = ', '.join(set(courses))
        
        prompt = f"""
        Analyze the following lead generation data and provide actionable insights:

        LEAD SUMMARY:
        - Total Leads: {total_leads}
        - Hot Leads: {hot_leads} ({hot_leads/total_leads*100:.1f}%)
        - Warm Leads: {warm_leads} ({warm_leads/total_leads*100:.1f}%)
        - Cold Leads: {cold_leads} ({cold_leads/total_leads*100:.1f}%)
        - Course Interests: {course_summary}

        PROVIDE INSIGHTS ON:
        1. Lead quality assessment
        2. Conversion probability
        3. Priority actions for each category
        4. Marketing strategy recommendations
        5. Course popularity trends

        Format as JSON with keys: quality_assessment, conversion_probability, priority_actions, marketing_strategy, course_trends
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a lead generation analyst. Provide actionable insights in JSON format."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=600,
                temperature=0.5
            )
            
            insights_text = response.choices[0].message.content.strip()
            
            # Try to parse as JSON
            try:
                insights = json.loads(insights_text)
            except json.JSONDecodeError:
                # If not valid JSON, return as text
                insights = {"analysis": insights_text}
            
            insights['generated_at'] = datetime.utcnow().isoformat()
            insights['total_leads_analyzed'] = total_leads
            
            return insights
            
        except Exception as e:
            logger.error(f"Insight generation failed: {str(e)}")
            return {"error": f"Could not generate insights: {str(e)}"}

# Example usage and testing
if __name__ == "__main__":
    # Initialize agent
    agent = LLMLeadAgent()
    
    # Test data
    test_leads = [
        {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+91-9876543210",
            "course_interest": "Web Development",
            "notes": "I need to start immediately, have a job interview next month"
        },
        {
            "name": "Jane Smith", 
            "email": "jane@example.com",
            "phone": "+91-8765432109",
            "course_interest": "Data Science",
            "notes": "Considering a career change, would like more information"
        },
        {
            "name": "Bob Johnson",
            "email": "bob@example.com", 
            "phone": "",
            "course_interest": "Digital Marketing",
            "notes": "Just browsing, maybe in the future"
        }
    ]
    
    # Process leads
    print("Processing leads with LLM agent...")
    processed = agent.process_lead_batch(test_leads)
    
    for lead in processed:
        print(f"\nName: {lead['name']}")
        print(f"Classification: {lead['lead_category']}")
        print(f"Email template preview: {lead['email_template'][:100]}...")
    
    # Generate insights
    print("\nGenerating insights...")
    insights = agent.analyze_lead_insights(processed)
    print(json.dumps(insights, indent=2))