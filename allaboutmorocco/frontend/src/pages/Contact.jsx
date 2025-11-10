const Contact = () => (
  <div className="container mx-auto px-4 py-12 max-w-2xl">
    <h1 className="text-4xl font-bold mb-8">Contact Us</h1>
    <form className="space-y-4">
      <input type="text" placeholder="Name" className="w-full px-4 py-2 border rounded" />
      <input type="email" placeholder="Email" className="w-full px-4 py-2 border rounded" />
      <textarea placeholder="Message" rows="5" className="w-full px-4 py-2 border rounded"></textarea>
      <button className="bg-morocco-red text-white px-6 py-2 rounded">Send Message</button>
    </form>
  </div>
);

export default Contact;
